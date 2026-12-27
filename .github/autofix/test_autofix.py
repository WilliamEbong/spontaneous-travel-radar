import json
import unittest
from pathlib import Path

from autofix import LOG_CHARS, hold_reasons, issue_body, plan_report, started_before_the_failure

CONFIG = json.loads(Path(__file__).with_name("config.json").read_text(encoding="utf-8"))
TESTS = CONFIG["tests"][0]


def changed(name, status="modified", additions=3, deletions=1):
    return {
        "filename": name,
        "status": status,
        "additions": additions,
        "deletions": deletions,
        "changes": additions + deletions,
    }


class Gate(unittest.TestCase):
    def test_a_small_code_fix_with_a_new_test_may_merge(self):
        files = [changed(CONFIG["example"]), changed(f"{TESTS}test_new.py", "added", 20, 0)]
        self.assertEqual(hold_reasons(files, CONFIG), [])

    def test_anything_off_the_list_waits(self):
        for path in [
            *CONFIG["protected"],
            ".github/workflows/autofix.yml",
            "package-lock.json",
            "site/package-lock.json",
            "setup.py",
            "pytest.toml",
            ".npmrc",
            "data/latest.json",
            "content/firehose/2026-12-26.json",
            f"{TESTS}new/conftest.py",
            f"{TESTS}.hidden/a.py",
        ]:
            self.assertTrue(hold_reasons([changed(path, "added", 3, 0)], CONFIG), path)

    def test_weakening_an_existing_test_waits(self):
        self.assertTrue(hold_reasons([changed(f"{TESTS}test_old.py")], CONFIG))

    def test_deleted_renamed_binary_and_empty_changes_wait(self):
        for files in (
            [],
            [changed(CONFIG["example"], "removed")],
            [changed(CONFIG["example"], "renamed")],
            [changed(CONFIG["example"], additions=0, deletions=0)],
        ):
            self.assertTrue(hold_reasons(files, CONFIG))

    def test_large_changes_wait(self):
        self.assertTrue(hold_reasons([changed(CONFIG["example"], additions=401)], CONFIG))
        self.assertTrue(hold_reasons([changed(f"{CONFIG['example']}{n}") for n in range(13)], CONFIG))


class Report(unittest.TestCase):
    def test_one_open_issue_per_failure_and_three_repairs_a_day(self):
        self.assertEqual(plan_report(False, None, 0), "repair")
        self.assertEqual(plan_report(False, {"number": 1}, 0), "comment")
        self.assertEqual(plan_report(False, None, 3), "ask")
        self.assertEqual(plan_report(True, {"number": 1}, 1), "close")
        self.assertEqual(plan_report(True, None, 0), "nothing")

    def test_log_text_cannot_leave_its_block_and_keeps_its_end(self):
        body = issue_body("scan", "https://example.test/1", "x" * LOG_CHARS + "``` @someone the real error")
        self.assertEqual(body.count("```"), 2)
        self.assertIn("the real error\n```", body)

    def test_the_error_is_kept_when_cleanup_output_follows_it(self):
        log = "the real reason\n##[error]exit code 1\n" + "cleanup\n" * LOG_CHARS
        body = issue_body("ci", "https://example.test/1", log)
        self.assertIn("the real reason", body)
        self.assertNotIn("cleanup", body)

    def test_a_run_from_before_the_failure_is_no_proof_of_recovery(self):
        body = issue_body("ci", "https://github.com/o/r/actions/runs/200", "log")
        self.assertTrue(started_before_the_failure("199", body))
        self.assertFalse(started_before_the_failure("200", body))
        self.assertFalse(started_before_the_failure("201", body))
        self.assertFalse(started_before_the_failure("", body))


if __name__ == "__main__":
    unittest.main()
