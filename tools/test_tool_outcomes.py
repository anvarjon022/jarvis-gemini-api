"""Regression tests for tool calls that return without reporting an outcome."""

import io
import tempfile
import threading
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock, patch

from core import confirm, outcome
from core.action_loader import ActionRegistry
from core.plugin_loader import PluginRegistry
from core.tasks.tools import TaskTools


class ToolOutcomeTests(unittest.TestCase):
    def assert_unverified(self, report, action):
        self.assertTrue(report.startswith(f"status=unverified action={action} "))

    def test_blank_action_result_is_unverified(self):
        for value in (None, "", " \n", False):
            with self.subTest(value=value):
                handler = Mock(return_value=value)
                record = SimpleNamespace(valid=True, handler=handler)
                registry = ActionRegistry({"probe": record}, Mock())
                self.assert_unverified(registry.run("probe", {}), "probe")
                handler.assert_called_once()

    def test_blank_plugin_result_is_unverified(self):
        run = Mock(return_value="")
        registry = PluginRegistry({"probe": SimpleNamespace(valid=True, run=run)}, Mock())
        with patch("core.plugin_loader.get_plugin_enabled", return_value=True):
            self.assert_unverified(registry.run("probe", {}), "probe")
        run.assert_called_once()

    def test_existing_reports_are_preserved(self):
        for report in ("Weather: cloudy", outcome.done("probe", file="report.txt"),
                       outcome.started("probe", task_id="queued"), outcome.failed("probe", "offline")):
            with self.subTest(report=report):
                self.assertEqual(outcome.require_report("probe", report), report)

    def test_confirmed_callback_runs_once_and_reports_unknown_outcome(self):
        called = threading.Event()
        reports = []
        callback = Mock(return_value=None)

        def report(result):
            reports.append(result)
            called.set()

        with patch.object(confirm, "_show_cb", Mock()), patch.object(confirm, "_hide_cb", None), \
                patch.object(confirm, "_pending", None), patch.object(confirm, "_log"):
            confirm.request("probe", "Test approval", "", callback, report=report)
            callback.assert_not_called()
            confirm.resolve(True)
            self.assertTrue(called.wait(2))
            confirm.resolve(True)
        self.assert_unverified(reports[0], "confirmed_action")
        callback.assert_called_once()

    def test_background_tool_reports_unknown_without_wrapping_it_as_web_content(self):
        with tempfile.TemporaryDirectory() as folder:
            tools = TaskTools(Path(folder), ["web_search"])
            with patch.object(tools, "_action", return_value={"handler": Mock(return_value=None)}):
                self.assert_unverified(tools.execute("web_search", {}), "web_search")
            with patch.object(tools, "_action", return_value={"handler": Mock(return_value="Example")}):
                self.assertIn("<<<UNTRUSTED", tools.execute("web_search", {}))

    def test_cloud_dispatch_reports_unknown(self):
        from core.cloud import ToolBox

        handler = Mock(return_value=None)
        with tempfile.TemporaryDirectory() as folder:
            toolbox = ToolBox(None, Mock(), Path(folder))
            with patch.dict(toolbox._borrowed, {"web_search": {"handler": handler}}, clear=True):
                result = toolbox.execute("web_search", {}, {"origin": "telegram"})
                self.assert_unverified(result, "web_search")
        handler.assert_called_once()

    def test_cloud_dispatch_logs_tool_name_without_arguments(self):
        from core.cloud import ToolBox

        query = "synthetic private query"
        runtime = Mock()
        handler = Mock(return_value="synthetic private response")
        with tempfile.TemporaryDirectory() as folder:
            toolbox = ToolBox(None, runtime, Path(folder))
            runtime.log.reset_mock()
            with patch.dict(toolbox._borrowed, {"web_search": {"handler": handler}}, clear=True):
                result = toolbox.execute("web_search", {"query": query}, {"origin": "telegram"})
        handler.assert_called_once()
        self.assertEqual(handler.call_args.kwargs["parameters"], {"query": query})
        runtime.log.assert_called_once_with("[Tool] web_search")
        self.assertEqual(result, "synthetic private response")

    def test_cloud_file_reader_reports_unknown(self):
        from core.cloud import cloud_task_tools

        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "fixture.txt").write_text("Example", encoding="utf-8")
            tools = cloud_task_tools(root, ["file_processor"], SimpleNamespace(workspace=root))
            with patch.object(tools, "_action", return_value={"handler": Mock(return_value=" ")}):
                result = tools.execute("file_processor", {"file_path": "fixture.txt"})
        self.assert_unverified(result, "file_processor")

    def test_youtube_dispatch_reports_unknown(self):
        from actions import youtube_video

        for action in ("play", "summarize"):
            with self.subTest(action=action):
                handler = Mock(return_value="")
                with patch.dict(youtube_video._ACTION_MAP, {action: handler}):
                    report = youtube_video.youtube_video({"action": action})
                self.assert_unverified(report, "youtube_video")
                handler.assert_called_once()


class LiveToolOutcomeTests(unittest.IsolatedAsyncioTestCase):
    async def test_live_dispatch_does_not_present_an_empty_search_report(self):
        from main import JarvisLive

        app = JarvisLive.__new__(JarvisLive)
        app.ui = Mock(in_standby=False, muted=False)
        app._action_registry = Mock()
        app._action_registry.has.return_value = True
        app._action_registry.scheduling.return_value = None
        app._action_registry.run.return_value = None
        app._plugin_registry = Mock()
        app._plugin_registry.scheduling.return_value = None
        fc = SimpleNamespace(name="web_search", id="probe", args={"query": "test"})
        response = await app._execute_tool(fc)
        self.assertTrue(response.response["result"].startswith("status=unverified action=web_search "))
        app.ui.show_content.assert_not_called()
        app._action_registry.run.assert_called_once()

        app._action_registry.run.return_value = outcome.untrusted("web", "Example search result")
        response = await app._execute_tool(fc)
        self.assertEqual(response.response["result"], app._action_registry.run.return_value)
        app.ui.show_content.assert_called_once_with("SEARCH — test", "Example search result")

    async def test_live_dispatch_keeps_arguments_and_response_out_of_console(self):
        from main import JarvisLive

        app = JarvisLive.__new__(JarvisLive)
        app.ui = Mock(in_standby=False, muted=False)
        app._action_registry = Mock()
        app._action_registry.has.return_value = True
        app._action_registry.scheduling.return_value = None
        app._action_registry.run.return_value = "synthetic private response"
        app._plugin_registry = Mock()
        app._plugin_registry.scheduling.return_value = None
        fc = SimpleNamespace(name="web_search", id="probe", args={"query": "synthetic private query"})
        logs = io.StringIO()
        with redirect_stdout(logs):
            response = await app._execute_tool(fc)

        logged = logs.getvalue()
        self.assertIn("web_search", logged)
        self.assertIn(" ms", logged)
        self.assertNotIn("synthetic private", logged)
        self.assertEqual(response.response["result"], "synthetic private response")
