"""Run: python3 -m unittest discover tests. Uses no network and never touches the Keychain."""
import importlib.machinery, importlib.util, io, json, os, re, subprocess, tempfile, threading, unittest, urllib.parse, urllib.request
from contextlib import redirect_stdout
from pathlib import Path
from unittest import mock

path = str(Path(__file__).resolve().parent.parent / "bin" / "team")
import sys
sys.dont_write_bytecode = True
loader = importlib.machinery.SourceFileLoader("team", path)
team = importlib.util.module_from_spec(importlib.util.spec_from_loader("team", loader))
loader.exec_module(team)

WHO = {"slug": "test-agent", "app_id": 1, "client_id": "Iv1.x", "bot_id": 42}


class Identity(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.dir = self.tmp.name

    def env(self):
        # A home where Rich is fully logged in, which the member must not be able to use.
        home = Path(self.dir)
        (home / ".gitconfig").write_text(
            '[user]\n\tname = Owner\n\temail = owner@example.com\n[credential]\n\thelper = "!echo password=OWNER; echo username=owner #"\n'
            '[credential "https://github.com"]\n\thelper = "!echo password=OWNER; echo username=owner #"\n[commit]\n\tgpgsign = true\n')
        base = {"HOME": self.dir, "PATH": os.environ["PATH"], "GH_TOKEN": "OWNER", "GITHUB_TOKEN": "OWNER",
                "GIT_AUTHOR_NAME": "Owner", "SSH_AUTH_SOCK": "/owner"}
        return team.member_env(WHO, "MEMBER", self.dir + "/gh", base)

    def test_git_uses_only_the_members_token(self):
        out = subprocess.run(["git", "credential", "fill"], input="protocol=https\nhost=github.com\n\n",
                             env=self.env(), capture_output=True, text=True).stdout
        self.assertIn("password=MEMBER", out)
        self.assertNotIn("OWNER", out)

    def test_no_owner_login_left_in_the_environment(self):
        env = self.env()
        self.assertNotIn("OWNER", env.values())
        self.assertNotIn("SSH_AUTH_SOCK", env)
        self.assertEqual(env["GIT_SSH_COMMAND"], "false")

    def test_commit_is_the_members(self):
        env, repo = self.env(), self.dir + "/repo"
        subprocess.run(["git", "init", "-q", repo], env=env, check=True)
        subprocess.run(["git", "-C", repo, "commit", "-q", "--allow-empty", "-m", "x"], env=env, check=True)
        out = subprocess.run(["git", "-C", repo, "log", "-1", "--format=%an|%ae|%cn|%ce"], env=env,
                             capture_output=True, text=True).stdout.strip()
        mail = "42+test-agent[bot]@users.noreply.github.com"
        self.assertEqual(out, f"test-agent[bot]|{mail}|test-agent[bot]|{mail}")

    def test_ssh_remotes_become_https(self):
        env, repo = self.env(), self.dir + "/repo"
        subprocess.run(["git", "init", "-q", repo], env=env, check=True)
        subprocess.run(["git", "-C", repo, "remote", "add", "origin", "git@github.com:o/r.git"], env=env, check=True)
        for flag in ([], ["--push"]):
            out = subprocess.run(["git", "-C", repo, "remote", "get-url", *flag, "origin"], env=env,
                                 capture_output=True, text=True).stdout.strip()
            self.assertEqual(out, "https://github.com/o/r.git")

    def test_jwt_signature(self):
        key, pub, sig = (f"{self.dir}/{n}" for n in ("k", "p", "s"))
        subprocess.run(["openssl", "genrsa", "-out", key, "2048"], capture_output=True, check=True)
        subprocess.run(["openssl", "rsa", "-in", key, "-pubout", "-out", pub], capture_output=True, check=True)
        signed, _, mark = team.app_jwt("Iv1.x", Path(key).read_text()).rpartition(".")
        Path(sig).write_bytes(team.base64.urlsafe_b64decode(mark + "=" * (-len(mark) % 4)))
        r = subprocess.run(["openssl", "dgst", "-sha256", "-verify", pub, "-signature", sig],
                           input=signed.encode(), capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr)

    def test_nothing_runs_without_an_identity(self):
        with mock.patch.object(team, "access", side_effect=team.Problem("no")), mock.patch.object(team.subprocess, "run") as run, \
                mock.patch("sys.stderr", io.StringIO()):
            self.assertEqual(team.main(["as", "someone", "gh", "issue", "list"]), 1)
            run.assert_not_called()

    def test_only_gh_and_git(self):
        with self.assertRaises(team.Problem):
            team.run_as("someone", ["bash", "-c", "true"])

    def test_create(self):
        """The whole registration, with GitHub and the Keychain stood in for."""
        root = Path(self.dir)
        (root / "members/bo").mkdir(parents=True)
        (root / "roles").mkdir()
        (root / "team.md").write_text("| Bo | [QA](roles/qa.md) |\n")
        (root / "roles/permissions.json").write_text('{"qa": {"issues": "write"}}')
        seen, saved = {}, {}

        def browse(url):
            def go():
                page = urllib.request.urlopen(url).read().decode()
                seen["manifest"] = json.loads(team.html.unescape(re.search(r'name=manifest value="([^"]*)"', page)[1]))
                state = re.search(r"state=([\w-]+)", page)[1]
                try:
                    urllib.request.urlopen(url + "done?code=evil&state=wrong")
                except urllib.error.HTTPError as e:
                    seen["forged"] = e.code
                urllib.request.urlopen(f"{url}done?code=good&state={state}").read()
            threading.Thread(target=go, daemon=True).start()

        def api(method, path, token=None):
            seen.setdefault("calls", []).append(path)
            return {"id": 42} if path.startswith("/users/") else {
                "slug": "bo-agent", "id": 1, "client_id": "Iv1.x", "pem": "SECRET"}

        with mock.patch.multiple(team, ROOT=root, api=api, save_key=lambda n, k: saved.update({n: k})), \
                mock.patch.object(team.webbrowser, "open", browse), redirect_stdout(io.StringIO()) as out:
            team.create("bo")
        self.assertEqual(seen["forged"], 404)
        self.assertEqual(seen["calls"][0], "/app-manifests/good/conversions")
        self.assertEqual(seen["manifest"]["default_permissions"], {"metadata": "read", "issues": "write"})
        self.assertFalse(seen["manifest"]["public"])
        self.assertEqual(saved, {"bo": "SECRET"})
        written = (root / "members/bo/identity.json").read_text()
        self.assertEqual(json.loads(written)["slug"], "bo-agent")
        self.assertNotIn("SECRET", written + out.getvalue())


if __name__ == "__main__":
    unittest.main()
