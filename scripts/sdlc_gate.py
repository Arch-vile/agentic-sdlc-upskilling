#!/usr/bin/env python3
"""Record a gate result as an issue comment and update the issue's workflow tracking."""

import argparse
import difflib
import re
import subprocess
import sys

GATES = ("Vision", "Specification", "Design", "Implementation", "Acceptance")
RESULTS = ("passed", "blocked", "failed")
URL = re.compile(r"https?://[^\s)>\]]+")
# Branch links change under the reader; evidence must point at a full commit SHA.
MUTABLE = re.compile(r"https://github\.com/[^/\s]+/[^/\s]+/(?:blob|tree|raw|commit)/(?![0-9a-f]{40}(?:[/#?]|$))")
TRACKING = ("Stage", "State", "Next action / owner")


def check_evidence(items):
    if not items:
        raise ValueError("Give at least one --evidence link")
    for item in items:
        urls = URL.findall(item)
        if not urls:
            raise ValueError(f"Evidence has no link: {item}")
        for url in urls:
            if MUTABLE.match(url):
                raise ValueError(f"Use a permalink with a full commit SHA, not a branch link: {url}")


def check_next(text):
    if not re.search(r" / @[A-Za-z0-9](?:[A-Za-z0-9-]*[A-Za-z0-9])?\s*$", text):
        raise ValueError("--next must end with ' / @<github-login>' naming who acts next")


def comment(gate, result, evidence, note=None):
    parts = [f"{gate} — {result}", " · ".join(evidence)]
    if note:
        parts.append(note)
    return " | ".join(parts)


def update_body(body, values):
    for label, value in zip(TRACKING, values):
        pattern = re.compile(rf"^\*\*{re.escape(label)}:\*\*.*$", re.M)
        if len(pattern.findall(body)) != 1:
            raise ValueError(f"Issue body needs exactly one '**{label}:**' line")
        body = pattern.sub(lambda _: f"**{label}:** {value}", body)
    return body


def gh(*args, stdin=None):
    return subprocess.run(["gh", *args], input=stdin, check=True, capture_output=True, text=True).stdout


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--issue", required=True, help="Issue number or URL")
    parser.add_argument("--repo", help="owner/name, when not run inside the repository")
    parser.add_argument("--gate", required=True, choices=GATES)
    parser.add_argument("--result", required=True, choices=RESULTS)
    parser.add_argument("--evidence", action="append", default=[], help="Link with revision; repeat for several")
    parser.add_argument("--note", help="Decision-maker and date, or what is missing")
    parser.add_argument("--stage", required=True)
    parser.add_argument("--state", required=True)
    parser.add_argument("--next", required=True, help="Next action / @owner")
    parser.add_argument("--dry-run", action="store_true", help="Print the proposed update without publishing")
    args = parser.parse_args()
    repo = ["--repo", args.repo] if args.repo else []
    try:
        check_evidence(args.evidence)
        check_next(args.next)
        text = comment(args.gate, args.result, args.evidence, args.note)
        values = (args.stage, args.state, args.next)
        try:
            body = gh("issue", "view", args.issue, *repo, "--json", "body", "--jq", ".body").removesuffix("\n")
        except (OSError, subprocess.CalledProcessError):
            if not args.dry_run:
                raise
            print(f"Proposed comment:\n{text}\n\nProposed tracking (issue body unavailable):")
            print("\n".join(f"**{label}:** {value}" for label, value in zip(TRACKING, values)))
            return 0
        new_body = update_body(body, values)
        if args.dry_run:
            print(f"Proposed comment:\n{text}\n\nProposed issue body change:")
            sys.stdout.writelines(difflib.unified_diff(body.splitlines(True), new_body.splitlines(True), "issue", "updated"))
            return 0
        print(gh("issue", "comment", args.issue, *repo, "--body-file", "-", stdin=text).strip())
        gh("issue", "edit", args.issue, *repo, "--body-file", "-", stdin=new_body)
        print(f"Updated tracking: {' | '.join(values)}")
        return 0
    except ValueError as error:
        print(error, file=sys.stderr)
        return 2
    except (OSError, subprocess.CalledProcessError) as error:
        print(f"GitHub update failed: {getattr(error, 'stderr', '') or error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
