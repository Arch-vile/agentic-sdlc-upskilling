"""Local integration tests using synthetic Git histories (no GitHub credentials)."""

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

import sdlc_gate

SCRIPTS = Path(__file__).resolve().parent
DRAFT = '''---
generated:
  by: "pi/example"
  at: "2026-01-01T10:00:00+00:00"
verified: []
---

# Feature

## Scenarios

```gherkin
Feature: Feature
  Scenario: Show stage
    Then the stage is visible
  Scenario Outline: Show next action
    Then the next action is <action>
```
'''
APPROVED = DRAFT.replace('verified: []', 'verified:\n  - by: "human:reviewer"\n    at: "2026-01-01T10:05:00+00:00"')
SPEC = "spec/dashboard/spec.md"
QUEUE = "spec-drafts/dashboard/spec.md"


class HarnessTests(unittest.TestCase):
    def setUp(self):
        work = tempfile.TemporaryDirectory()
        self.addCleanup(work.cleanup)
        self.root = Path(work.name)
        self.git("init", "-q")
        self.git("config", "user.name", "Fixture")
        self.git("config", "user.email", "fixture@example.test")
        self.put(QUEUE, DRAFT)
        self.put("spec-drafts/dashboard/example.txt", "example")
        self.put("spec-drafts/dashboard/child/spec.md", DRAFT)
        self.put("spec/existing/spec.md", APPROVED)
        self.base = self.commit()

    def git(self, *args):
        return subprocess.check_output(["git", *args], cwd=self.root, text=True).strip()

    def put(self, path, text):
        dest = self.root / path
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(text, encoding="utf-8")

    def commit(self):
        self.git("add", "--all")
        self.git("commit", "-qm", "fixture")
        return self.git("rev-parse", "HEAD")

    def approval(self, spec=APPROVED):
        (self.root / QUEUE).unlink()
        (self.root / "spec-drafts/dashboard/example.txt").unlink()
        self.put(SPEC, spec)
        self.put("spec/dashboard/example.txt", "example")

    def event(self, head, branch, title, *, repo=1, body=""):
        self.put(".git/event.json", json.dumps({"pull_request": {
            "head": {"ref": branch, "repo": {"id": repo}, "sha": head},
            "base": {"repo": {"id": 1}, "sha": self.base}, "title": title, "body": body,
        }}))

    def command(self, script, *args):
        return subprocess.run([sys.executable, "-B", str(SCRIPTS / script), *args],
                              cwd=self.root, capture_output=True, text=True)

    def guard(self, head, *, signoff=None, branch="spec/dashboard", repo=1):
        self.event(head, branch, "Approve spec: Dashboard", repo=repo)
        comment = {"author_association": "COLLABORATOR", "user": {"login": "reviewer", "type": "User"},
                   "body": f"Approve spec: {signoff or self.base}"}
        self.put(".git/comments.json", json.dumps([comment]))
        return self.command("sdlc_spec_guard.py", self.base, head, "--event", ".git/event.json",
                            "--comments", ".git/comments.json")

    def test_exact_approval_passes_and_stale_or_fork_signoff_fails(self):
        self.approval()
        head = self.commit()
        result = self.guard(head, signoff=head)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("exact head", self.guard(head).stderr)
        self.assertNotEqual(self.guard(head, signoff=head, repo=2).returncode, 0)

    def test_mixed_approval_fails(self):
        self.approval()
        self.put("app/main.py", "pass\n")
        head = self.commit()
        self.assertIn("outside the selected draft", self.guard(head, signoff=head).stderr)

    def test_moving_a_child_draft_fails(self):
        self.approval()
        (self.root / "spec-drafts/dashboard/child/spec.md").unlink()
        self.put("spec/dashboard/child/spec.md", DRAFT)
        head = self.commit()
        self.assertIn("child draft", self.guard(head, signoff=head).stderr)

    def test_behavior_change_inside_approval_fails(self):
        self.approval(APPROVED.replace("stage is visible", "stage is hidden"))
        head = self.commit()
        self.assertIn("match the queued draft", self.guard(head, signoff=head).stderr)

    def test_implementation_may_not_move_an_approved_spec_out(self):
        (self.root / "spec/existing/spec.md").rename(self.root / "not-a-spec.md")
        head = self.commit()
        self.assertNotEqual(self.guard(head, branch="feature/dashboard").returncode, 0)

    def test_non_spec_diff_passes_guard(self):
        self.put("app/main.py", "pass\n")
        head = self.commit()
        self.assertEqual(self.guard(head, branch="feature/dashboard").returncode, 0)

    def test_scenario_matrix_fails_for_missing_and_failed_checks(self):
        self.put("tests/scenarios/existing.json", json.dumps({"Show stage": [sys.executable, "-c", "raise SystemExit(7)"]}))
        result = self.command("sdlc_scenarios.py", "--spec", "spec/existing/spec.md")
        self.assertEqual(result.returncode, 1)
        self.assertIn("Show stage | FAIL — exit 7", result.stdout)
        self.assertIn("Show next action | FAIL — missing", result.stdout)

    def test_agent_instruction_changes_do_not_require_a_product_spec(self):
        self.put(".claude/rules/workshop-harness.md", "Read the shared skills.\n")
        self.put(".github/copilot-instructions.md", "Read the shared skills.\n")
        self.event(self.commit(), "docs/agents", "Document the harness")
        result = self.command("sdlc_scenarios.py", "--event", ".git/event.json")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("not applicable", result.stdout)

    def test_pr_cannot_skip_scenarios_by_omitting_spec_reference(self):
        self.put("app/main.py", "pass\n")
        self.event(self.commit(), "feature/dashboard", "Dashboard")
        result = self.command("sdlc_scenarios.py", "--event", ".git/event.json")
        self.assertEqual(result.returncode, 1)
        self.assertIn("exactly one", result.stdout)

    def test_ci_reports_two_passes_for_the_current_head(self):
        self.put("tests/scenarios/existing.json", json.dumps({
            name: [sys.executable, "-c", "assert 1 == 1"] for name in ("Show stage", "Show next action")
        }))
        head = self.commit()
        self.event(head, "feature/dashboard", "Dashboard", body="Spec: spec/existing/spec.md\n")
        result = self.command("sdlc_scenarios.py", "--event", ".git/event.json")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn(head, result.stdout)
        self.assertEqual(result.stdout.count("| PASS |"), 2)


SHA = "8c1c5cff1adf70365b784149433486f84c883e40"
REPO = "https://github.com/example/repo"
TRACKED = "### Workflow tracking\n\n**Stage:** Design\n**State:** Blocked\n**Next action / owner:** Authorize / @author\n\n- Implementation PR:\n"


class GateRecordTests(unittest.TestCase):
    def test_comment_follows_the_evidence_convention(self):
        text = sdlc_gate.comment("Design", "passed", [f"[design]({REPO}/blob/{SHA}/docs/design/x.md)", f"{REPO}/pull/12"],
                                 "@author authorized, 2026-12-17")
        self.assertEqual(text, f"Design — passed | [design]({REPO}/blob/{SHA}/docs/design/x.md) · {REPO}/pull/12"
                               " | @author authorized, 2026-12-17")

    def test_branch_links_and_missing_links_are_rejected(self):
        sdlc_gate.check_evidence([f"{REPO}/blob/{SHA}/spec/x/spec.md", f"{REPO}/pull/11#issuecomment-1"])
        for bad in ([], ["approved in chat"], [f"{REPO}/blob/main/spec/x/spec.md"], [f"{REPO}/commit/8c1c5cf"]):
            with self.assertRaises(ValueError):
                sdlc_gate.check_evidence(bad)

    def test_next_action_must_name_a_github_owner(self):
        sdlc_gate.check_next("Authorize the design / @Arch-vile")
        for bad in ("Authorize the design", "Authorize / spec author", "Authorize / @"):
            with self.assertRaises(ValueError):
                sdlc_gate.check_next(bad)

    def test_body_update_changes_only_tracking_lines(self):
        body = sdlc_gate.update_body(TRACKED, ("Implementation", "In progress", "Build / @agent"))
        self.assertEqual(body, TRACKED.replace("Design\n", "Implementation\n").replace("Blocked", "In progress")
                         .replace("Authorize / @author", "Build / @agent"))

    def test_body_without_or_with_duplicate_tracking_fails(self):
        for body in (TRACKED.replace("**State:** Blocked\n", ""), TRACKED + "**Stage:** Other\n"):
            with self.assertRaises(ValueError):
                sdlc_gate.update_body(body, ("Design", "Blocked", "Authorize / @author"))


if __name__ == "__main__":
    unittest.main()
