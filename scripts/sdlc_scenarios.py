#!/usr/bin/env python3
"""Run one executable check for every named scenario in an approved spec."""

import argparse
import html
import json
import os
from pathlib import Path
import re
import subprocess
import sys

from sdlc_spec_guard import SPEC_PATH, changed_paths, git


# Pilot tooling/docs can land before there is an app. Unknown paths are not exempt.
NON_PRODUCT = re.compile(
    r"(?:\.agents/.*|\.pi/.*|\.github/.*|\.claude/rules/.*\.md|docs/.*\.md|"
    r"docs/workshops/agentic-sdlc-harness-map\.html|spec/.*|spec-drafts/.*|"
    r"scripts/(?:check-okf\.sh|sdlc_gate\.py|sdlc_spec_guard\.py|sdlc_scenarios\.py|test_sdlc\.py)|"
    r"AGENTS\.md|README\.md|HARNESS-CHANGELOG\.md|lefthook\.yml|\.gitignore|\.gitattributes)"
)


def scenario_names(text):
    sections = re.findall(r"^## Scenarios[ \t]*\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    if len(sections) != 1:
        raise ValueError("Expected one ## Scenarios section")
    blocks = re.findall(r"^```gherkin[ \t]*\n(.*?)^```[ \t]*$", sections[0], re.M | re.S)
    if len(blocks) != 1:
        raise ValueError("Expected one fenced gherkin block")
    names = [name.strip() for name in re.findall(r"^[ \t]*Scenario(?: Outline)?:([^\n]*)", blocks[0], re.M)]
    if not names or "" in names or len(set(names)) != len(names):
        raise ValueError("Scenario names must be nonempty and unique")
    return names


def unique_object(items):
    result = {}
    for key, value in items:
        if key in result:
            raise ValueError(f"Duplicate JSON key: {key}")
        result[key] = value
    return result


def report(text):
    print(text, flush=True)
    if summary := os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(summary, "a", encoding="utf-8") as file:
            file.write(text + "\n")


def run(spec, revision=None):
    if not re.fullmatch(SPEC_PATH, spec):
        raise ValueError("Use a spec path such as spec/<feature>/spec.md")
    working_spec = Path(spec).read_bytes()
    if revision and working_spec != git("show", f"{revision}:{spec}"):
        raise ValueError("Spec on the PR head differs from current base; update the branch")
    names = scenario_names(working_spec.decode("utf-8"))
    manifest_path = Path("tests/scenarios") / (spec[len("spec/"):-len("/spec.md")] + ".json")
    manifest_error = None
    try:
        mapping = json.loads(manifest_path.read_text(encoding="utf-8"), object_pairs_hook=unique_object)
        if not isinstance(mapping, dict):
            raise ValueError("Manifest must be an object mapping names to argv arrays")
    except (OSError, ValueError) as error:
        manifest_error = str(error)
        mapping = {}
    extra = mapping.keys() - set(names)
    outcomes = []
    for name in names:
        cmd = mapping.get(name)
        if not isinstance(cmd, list) or not cmd or not all(isinstance(s, str) and s and "\0" not in s for s in cmd):
            outcomes.append((name, "FAIL — missing or invalid check"))
            continue
        print(f"Running scenario: {name}", flush=True)
        try:
            result = subprocess.run(cmd, check=False, timeout=120)
            status = "PASS" if result.returncode == 0 else f"FAIL — exit {result.returncode}"
        except (OSError, subprocess.TimeoutExpired) as error:
            print(error, file=sys.stderr)
            status = "FAIL — could not run or timed out"
        outcomes.append((name, status))
    sha = git("rev-parse", "HEAD").decode().strip()
    report(f"## Scenario checks\n\nSpec: `{spec}` · Tested HEAD: `{sha}`\n\n| Scenario | Result |\n| --- | --- |")
    for name, result in outcomes:
        report(f"| {html.escape(name).replace('|', '&#124;')} | {result} |")
    if manifest_error or extra:
        print(f"Invalid manifest: {manifest_error or 'unknown scenario name(s): ' + ', '.join(sorted(extra))}", file=sys.stderr)
    return int(bool(manifest_error or extra or any(result != "PASS" for _, result in outcomes)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--spec", help="Run locally for this spec path")
    source.add_argument("--event", type=Path, help="GitHub pull request event payload")
    args = parser.parse_args()
    try:
        if args.spec:
            return run(args.spec)
        pr = json.loads(args.event.read_text())["pull_request"]
        base, head = pr["base"]["sha"], pr["head"]["sha"]
        if git("rev-parse", "HEAD").decode().strip() != head:
            raise ValueError("Checkout is not the event PR head")
        ancestor = git("merge-base", base, head).decode().strip()
        if all(NON_PRODUCT.fullmatch(path) for path in changed_paths(ancestor, head)):
            report(f"Scenario checks not applicable: only harness, docs or spec paths changed at `{head}`.")
            return 0
        specs = re.findall(r"^Spec:[ \t]*([^\n]+)", pr.get("body") or "", re.M)
        if len(specs) != 1:
            raise ValueError("Product changes require exactly one 'Spec: spec/<path>/spec.md' line in the PR body")
        return run(specs[0].strip(), base)
    except (OSError, KeyError, TypeError, ValueError, subprocess.SubprocessError) as error:
        report(f"Scenario checks failed to start: {html.escape(str(error))}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
