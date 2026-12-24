"""Run: python3 -m unittest discover tests. Uses no network and never touches the Keychain."""
import importlib.machinery, importlib.util, io, json, sys, tempfile, unittest, urllib.error
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest import mock

sys.dont_write_bytecode = True
path = str(Path(__file__).resolve().parent.parent / "bin" / "slack")
loader = importlib.machinery.SourceFileLoader("slack", path)
slack = importlib.util.module_from_spec(importlib.util.spec_from_loader("slack", loader))
loader.exec_module(slack)


class Slack(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        (root / "members" / "tove").mkdir(parents=True)
        (root / "members" / "tove" / "identity.json").write_text('{"app_id": 7}')
        (root / "slack.json").write_text('{"team": "T", "owner": "U1", "channels": {"team": "C1"}}')
        self.calls, self.replies, self.channel, self.now = [], [], [], 1000.0
        for target, value in {"ROOT": root, "CONFIG": root / "slack.json", "load_token": lambda: "xoxb-test",
                              "save_token": mock.Mock(), "api": self.api}.items():
            p = mock.patch.object(slack, target, value)
            p.start()
            self.addCleanup(p.stop)
        for name, value in {"time": lambda: self.now, "sleep": self.sleep}.items():
            p = mock.patch.object(slack.time, name, value)
            p.start()
            self.addCleanup(p.stop)

    def sleep(self, seconds):
        self.now += seconds

    def api(self, method, token, **args):
        self.calls.append((method, args))
        if method == "chat.postMessage":
            return {"ts": "900.1"}
        if method == "conversations.replies":
            reply = self.replies.pop(0) if len(self.replies) > 1 else self.replies[0]
            if isinstance(reply, Exception):
                raise reply
            return {"messages": reply}
        if method == "conversations.history":
            return {"messages": self.channel}
        raise AssertionError(method)

    def run_cli(self, *args, text=""):
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err), mock.patch.object(sys, "stdin", io.StringIO(text)):
            return slack.main(list(args)), out.getvalue(), err.getvalue()

    def test_posts_as_the_member(self):
        code, out, _ = self.run_cli("post", "tove", "#team", "5.0", text="Passed.\n")
        args = self.calls[0][1]
        self.assertEqual((code, out.strip()), (0, "900.1"))
        self.assertEqual((args["username"], args["channel"], args["thread_ts"], args["text"]), ("Tove", "C1", "5.0", "Passed."))
        self.assertIn("/in/7?", args["icon_url"])

    def test_text_cannot_mention_anyone_but_ask_mentions_rich(self):
        self.run_cli("ask", "tove", "team", text="A <!channel> & B?")
        self.assertEqual(self.calls[0][1]["text"], "<@U1> A &lt;!channel&gt; &amp; B?")

    def test_refuses_secrets_empty_unknown(self):
        for args, text in [(("post", "tove", "team"), "token xoxb-1-2"), (("post", "tove", "team"), " "),
                           (("post", "tove", "team"), "-----BEGIN RSA PRIVATE KEY"),
                           (("post", "../tove", "team"), "hi"), (("post", "nobody", "team"), "hi"),
                           (("post", "tove", "elsewhere"), "hi")]:
            self.assertEqual(self.run_cli(*args, text=text)[0], 1, (args, text))
        self.assertEqual(self.calls, [])

    def test_waits_for_rich_only_and_for_the_whole_answer(self):
        ask = {"ts": "900.1", "user": "UB", "bot_id": "B", "text": "?"}
        other = {"ts": "990.0", "user": "U2", "text": "I approve"}
        bot = {"ts": "991.0", "user": "U1", "bot_id": "B", "text": "I approve"}
        first = {"ts": "1010.0", "user": "U1", "text": "The second"}
        second = {"ts": "1030.0", "user": "U1", "text": "one &amp; soon"}
        self.replies = [[ask], slack.Problem("Couldn't reach Slack: offline"), [ask, other, bot],
                        [ask, other, first], [ask, other, first, second]]
        code, out, _ = self.run_cli("wait", "team", "900.1")
        self.assertEqual(code, 0)
        self.assertEqual([line.split("]: ")[1] for line in out.splitlines()], ["The second", "one & soon"])
        self.assertGreaterEqual(self.now, 1075)

    def test_an_answer_in_the_channel_counts_once(self):
        old = {"ts": "800.0", "user": "U1", "text": "earlier"}
        both = {"ts": "910.0", "user": "U1", "subtype": "thread_broadcast", "text": "a note"}
        self.replies = [[both]]
        self.channel = [{"ts": "920.0", "user": "U1", "text": "please"}, both, old]
        code, out, _ = self.run_cli("wait", "team", "900.1")
        self.assertEqual([line.split("]: ")[1] for line in out.splitlines()], ["a note", "please"])

    def test_wait_gives_up_and_real_errors_stop_it(self):
        self.replies = [[]]
        self.assertEqual(self.run_cli("wait", "team", "900.1", "2")[0], 3)
        self.replies = [slack.Problem("Slack refused conversations.replies: invalid_auth")]
        self.assertEqual(self.run_cli("wait", "team", "900.1")[0], 1)

    def test_add_makes_a_project_channel_and_keeps_the_others(self):
        made = []

        def api(method, _token, **args):
            made.append((method, args))
            return {"conversations.list": {"channels": [{"name": "team", "id": "C1"}]},
                    "conversations.create": {"channel": {"id": "C9"}}}.get(method, {})

        with mock.patch.object(slack, "api", api):
            self.assertEqual(self.run_cli("add", "#new-app")[0], 0)
            self.assertEqual(json.loads(slack.CONFIG.read_text()),
                             {"team": "T", "owner": "U1", "channels": {"team": "C1", "new-app": "C9"}})
            self.assertIn(("conversations.invite", {"channel": "C9", "users": "U1"}), made)
            made.clear()
            self.assertEqual(self.run_cli("add", "new-app")[0], 0)
            self.assertEqual(self.run_cli("add", "New App")[0], 1)
            self.assertEqual(made, [])

    def test_setup_needs_a_terminal(self):
        code, _, err = self.run_cli("setup", text="xoxb-1")
        self.assertEqual(code, 1)
        self.assertIn("Terminal", err)
        slack.save_token.assert_not_called()


class Setup(unittest.TestCase):
    def run_setup(self, answer, token="xoxb-1-a", taken=(), before=("click-pocket",)):
        calls = []

        def api(method, _token, **args):
            calls.append((method, args))
            if method == "conversations.invite" and args["channel"] == "C1":
                raise slack.Problem("Slack refused conversations.invite: already_in_channel")
            if method == "conversations.create" and args["name"] in taken:
                raise slack.Problem("Slack refused conversations.create: name_taken")
            return {"auth.test": {"team": "T"},
                    "users.list": {"members": [{"id": "U2", "name": "x"}, {"id": "U1", "name": "rich", "is_primary_owner": True}]},
                    "conversations.list": {"channels": [{"name": "team", "id": "C1"}]},
                    "conversations.create": {"channel": {"id": "C2"}}}.get(method, {})

        tty = mock.Mock(isatty=lambda: True)
        with tempfile.TemporaryDirectory() as d, mock.patch.object(slack, "CONFIG", Path(d) / "slack.json"), \
             mock.patch.object(slack, "api", api), mock.patch.object(slack, "save_token") as save, \
             mock.patch.object(slack.getpass, "getpass", return_value=token), mock.patch("builtins.input", return_value=answer), \
             mock.patch.object(sys, "stdin", tty), redirect_stdout(io.StringIO()) as out, redirect_stderr(io.StringIO()):
            if before:
                slack.CONFIG.write_text(json.dumps({"team": "T", "owner": "U1", "channels": dict.fromkeys(before, "C0")}))
            start = slack.CONFIG.read_text() if before else None
            code = slack.main(["setup"])
            saved = slack.CONFIG.read_text() if slack.CONFIG.exists() else None
            saved = None if saved == start else saved
        return code, saved, save, out.getvalue(), calls

    def test_saves_ids_only(self):
        code, saved, save, out, _ = self.run_setup("y")
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(saved), {"team": "T", "owner": "U1", "channels": {"team": "C1", "click-pocket": "C2"}})
        save.assert_called_once_with("xoxb-1-a")
        self.assertNotIn("xoxb", saved + out)

    def test_a_first_setup_makes_only_the_team_channel(self):
        code, saved, *_ = self.run_setup("y", before=())
        self.assertEqual((code, json.loads(saved)["channels"]), (0, {"team": "C1"}))

    def test_a_taken_name_gets_another(self):
        code, saved, _, out, calls = self.run_setup("y", taken=["click-pocket"])
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(saved)["channels"]["click-pocket"], "C2")
        self.assertIn("#click-pocket-agents (#click-pocket was taken)", out)
        self.assertEqual(self.run_setup("y", taken=["click-pocket", "click-pocket-agents", "click-pocket-agents-2"])[0], 1)

    def test_changes_nothing_without_a_yes_or_a_bot_token(self):
        for answer, token in [("", "xoxb-1-a"), ("y", "xoxp-1-a")]:
            code, saved, save, _, calls = self.run_setup(answer, token)
            self.assertEqual((code, saved), (1, None))
            save.assert_not_called()
            self.assertFalse([m for m, _ in calls if m.startswith("conversations.")])


class Retry(unittest.TestCase):
    def test_rate_limit_waits_then_retries(self):
        limited = urllib.error.HTTPError("u", 429, "", {"Retry-After": "7"}, None)
        ok = mock.MagicMock()
        ok.__enter__.return_value = io.BytesIO(b'{"ok": true}')
        with mock.patch.object(slack.urllib.request, "urlopen", side_effect=[limited, ok]), \
             mock.patch.object(slack.time, "sleep") as sleep:
            self.assertTrue(slack.api("auth.test", "t")["ok"])
        sleep.assert_called_once_with(7)


if __name__ == "__main__":
    unittest.main()
