"""Run: python3 -m unittest discover tests. Uses no network, no model and no Slack."""
import importlib.machinery, importlib.util, io, json, os, subprocess, sys, tempfile, unittest
from pathlib import Path
from unittest import mock

path = str(Path(__file__).resolve().parent.parent / "bin" / "contractor")
sys.dont_write_bytecode = True
loader = importlib.machinery.SourceFileLoader("contractor", path)
contractor = importlib.util.module_from_spec(importlib.util.spec_from_loader("contractor", loader))
loader.exec_module(contractor)

NOW = 1798650000


def record(used, at="2026-12-30T17:00:00.000Z", resets=NOW + 600):
    windows = {"five_hour": {"utilization": used, "resetsAt": resets}, "seven_day": {"utilization": 0.21, "resetsAt": NOW + 9999}}
    payload = {"type": "rate_limit_event", "rate_limit_info": {"unifiedWindows": windows}, "written_at": at}
    return f"[{at}] NTIVE: " + json.dumps({"event": {"payload": payload}}, separators=(",", ":")) + "\n"


class Usage(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.logs = Path(tmp.name)

    def usage(self, **files):
        for name, text in files.items():
            (self.logs / f"events.{name}.log").write_text(text)
        return contractor.usage(self.logs, NOW)

    def test_thresholds(self):
        for used, word in ((0.69, "NORMAL"), (0.7, "OFFLOAD"), (0.89, "OFFLOAD"), (0.9, "STOP"), (1, "STOP")):
            self.assertTrue(self.usage(a=record(used)).startswith(word), used)

    def test_newest_record_wins_across_sessions(self):
        out = self.usage(a=record(0.95, "2026-12-30T17:05:00.000Z"), b=record(0.1, "2026-12-30T16:00:00.000Z"))
        self.assertIn("95% used", out)

    def test_unknown_is_never_normal(self):
        self.assertTrue(self.usage().startswith("UNKNOWN"))
        self.assertTrue(self.usage(a=record(0.95, resets=NOW - 1)).startswith("UNKNOWN"))
        self.assertTrue(self.usage(a="[x] NTIVE: {" + contractor.EVENT + "broken\n").startswith("UNKNOWN"))

    def test_a_record_quoted_in_a_chat_is_ignored(self):
        self.assertTrue(self.usage(a=json.dumps({"text": record(0.95)})).startswith("UNKNOWN"))


class Job(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.addCleanup(os.chdir, os.getcwd())
        self.main, self.tree = Path(tmp.name) / "main", Path(tmp.name) / "tree"
        for args in (["init", "-q", self.main], ["-C", self.main, "-c", "user.name=t", "-c", "user.email=t@example.com",
                     "-c", "commit.gpgsign=false", "commit", "-q", "--allow-empty", "-m", "x"],
                     ["-C", self.main, "worktree", "add", "-q", self.tree]):
            subprocess.run(["git", *map(str, args)], check=True, capture_output=True)

    def test_only_a_clean_worktree_will_do(self):
        os.chdir(self.main)
        self.assertRaises(contractor.Problem, contractor.check_folder)
        os.chdir(self.tree)
        contractor.check_folder()
        (self.tree / "new.txt").write_text("x")
        self.assertRaises(contractor.Problem, contractor.check_folder)

    def test_no_job_without_telling_rich(self):
        os.chdir(self.tree)
        real, started = subprocess.run, []

        def fake(command, **kw):
            if command[0] == "git":
                return real(command, **kw)
            started.append(command[0])
            return subprocess.CompletedProcess(command, 1, "", "slack: down")
        with mock.patch.object(contractor.subprocess, "run", fake), mock.patch("sys.stdin", io.StringIO("Do it")):
            self.assertRaises(contractor.Problem, contractor.run, "team", "a job")
        self.assertEqual([Path(c).name for c in started], ["slack"])

    def test_no_logins_and_the_rules_are_set(self):
        env = contractor.contractor_env("/empty", {"PATH": "/bin", "GH_TOKEN": "x", "GITHUB_TOKEN": "x",
                                                   "SSH_AUTH_SOCK": "/x", "OPENCODE_CONFIG_CONTENT": "{}"})
        self.assertFalse({"GH_TOKEN", "GITHUB_TOKEN", "SSH_AUTH_SOCK"} & env.keys())
        denied = {r["resource"] for r in json.loads(env["OPENCODE_CONFIG_CONTENT"])["permissions"] if r["effect"] == "deny"}
        self.assertLessEqual({"gh *", "git push *", "git commit *"}, denied)

    def test_the_lead_is_found(self):
        self.assertEqual(contractor.lead(), "corbel")


if __name__ == "__main__":
    unittest.main()
