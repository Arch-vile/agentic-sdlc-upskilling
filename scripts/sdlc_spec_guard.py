#!/usr/bin/env python3
"""Check a PR diff without checking out or running anything from its head."""

import argparse
from datetime import datetime
import json
from pathlib import Path
import re
import subprocess
import sys

SLUG = r"[a-z0-9]+(?:-[a-z0-9]+)*"
SPEC_PATH = rf"spec/(?:{SLUG}/)+spec\.md"
TIMESTAMP = r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(?:\.\d+)?(?:Z|[+-]\d\d:\d\d)"


def git(*args):
    return subprocess.check_output(["git", *args])


def paths(data):
    return {entry.decode("utf-8") for entry in data.split(b"\0") if entry}


def changed_paths(base, head):
    # No rename detection: check both the source and destination of a rename.
    return paths(git("diff", "--name-only", "--no-renames", "-z", base, head, "--"))


def tree(ref, prefix):
    result = {}
    for entry in git("ls-tree", "-r", "-z", ref, "--", prefix).split(b"\0"):
        if entry:
            info, path = entry.decode("utf-8").split("\t", 1)
            result[path] = tuple(info.split())  # mode, object type and OID
    return result


def fail_unless(condition, message):
    if not condition:
        raise ValueError(message)


def metadata(text):
    fail_unless(text.startswith("---\n") and "\n---\n" in text[4:], "Missing spec front matter")
    front, body = text[4:].split("\n---\n", 1)
    blocks = list(re.finditer(r"^verified:(?:[^\n]*)(?:\n[ \t]+[^\n]*)*", front, re.M))
    fail_unless(len(blocks) == 1, "Expected one verified field")
    block = blocks[0]
    return front[:block.start()] + front[block.end():], body, block.group()


def validate_approval(base, head, changed, branch, title, same_repo, comments):
    fail_unless(same_repo and re.fullmatch(rf"spec/{SLUG}(?:/{SLUG})*", branch)
                and title.startswith("Approve spec: ") and title[len("Approve spec: "):].strip(),
                "Protected spec changes require a dedicated same-repository spec/<path> approval PR")
    draft_dir = f"spec-drafts/{branch[5:]}/"
    spec_file = branch + "/spec.md"
    draft_file = draft_dir + "spec.md"
    drafts = tree(base, draft_dir)
    approved = tree(head, branch + "/")
    fail_unless(draft_file in drafts and spec_file in approved, "The selected draft must be queued on the base branch")
    moved = {p for p in changed if p.startswith(draft_dir)}
    fail_unless(draft_file in moved, "Approval must remove the queued draft")
    allowed = moved | {branch + "/" + p[len(draft_dir):] for p in moved}
    fail_unless(changed <= allowed, "Approval PR contains changes outside the selected draft move")
    fail_unless(not moved & tree(head, draft_dir).keys(), "Moved draft files must be removed from the queue")
    for path in sorted(moved):
        relative = path[len(draft_dir):]
        dest = branch + "/" + relative
        if path == draft_file:
            fail_unless(drafts[path][:2] == approved[dest][:2] == ("100644", "blob"), "Specs must be regular files")
            continue
        # Do not let a parent approval move a nested feature draft or its attachments.
        ancestors = relative.split("/")[:-1]
        fail_unless(not any(draft_dir + "/".join(ancestors[:i]) + "/spec.md" in drafts
                            for i in range(1, len(ancestors) + 1)), "Approval moves a child draft")
        fail_unless(path in drafts and drafts[path][0] == "100644" and drafts[path] == approved.get(dest),
                    "Supporting files must move unchanged from the queued draft")
    draft = metadata(git("show", f"{base}:{draft_file}").decode("utf-8"))
    final = metadata(git("show", f"{head}:{spec_file}").decode("utf-8"))
    fail_unless(draft[:2] == final[:2], "Approved spec must match the queued draft outside verified")
    verified = re.fullmatch(rf'verified:\n  - by: "human:([A-Za-z0-9-]+)"\n    at: "({TIMESTAMP})"', final[2])
    generated = re.search(rf'^generated:[ \t]*\n(?:[ \t]+[^\n]*\n)*?  at: "?({TIMESTAMP})"?$', final[0], re.M)
    fail_unless(verified and generated, "Missing canonical human verification or generated timestamp")
    fail_unless(datetime.fromisoformat(verified[2].replace("Z", "+00:00")) >=
                datetime.fromisoformat(generated[1].replace("Z", "+00:00")), "Verification predates generation")
    fail_unless(any((c.get("user") or {}).get("type") == "User"
                    and c["user"].get("login", "").lower() == verified[1].lower()
                    and c.get("author_association") in {"OWNER", "MEMBER", "COLLABORATOR"}
                    and c.get("body", "").strip() == f"Approve spec: {head}"
                    for c in comments), "Missing approver's repository-member comment for this exact head")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("base")
    parser.add_argument("head")
    parser.add_argument("--event", type=Path, required=True)
    parser.add_argument("--comments", type=Path, required=True)
    args = parser.parse_args()
    try:
        pr = json.loads(args.event.read_text())["pull_request"]
        # Use the same comparison as a GitHub three-dot PR diff. For approval,
        # also require changes to apply to the currently queued draft on base.
        ancestor = git("merge-base", args.base, args.head).decode().strip()
        changed = changed_paths(ancestor, args.head)
        if not any(path == "spec" or path.startswith("spec/") for path in changed):
            print("PASS: approved specs unchanged")
            return 0
        fail_unless(ancestor == args.base, "Update the approval branch to the current PR base and obtain fresh sign-off")
        validate_approval(args.base, args.head, changed, pr["head"]["ref"], pr["title"],
                          pr["head"]["repo"]["id"] == pr["base"]["repo"]["id"],
                          json.loads(args.comments.read_text()))
        print("PASS: dedicated approval move with exact-head human sign-off")
        return 0
    except (ValueError, KeyError, TypeError, OSError, subprocess.SubprocessError) as error:
        print(f"FAIL: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
