"""Verify that video tools publish an output only after a successful conversion."""

import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from actions.file_processor import _process_video


class VideoOutputTests(unittest.TestCase):
    def test_failed_conversion_preserves_previous_file(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "source.mp4"
            path.touch()
            out = Path(folder) / "source_converted.mp4"
            out.write_bytes(b"previous video")

            def partial_output(command, **kwargs):
                if command[-1] == "-version":
                    return subprocess.CompletedProcess(command, 0)
                Path(command[-1]).write_bytes(b"partial output")
                return subprocess.CompletedProcess(command, 1)

            with patch("actions.file_processor.subprocess.run", side_effect=partial_output):
                result = _process_video(path, "convert", {})
            self.assertIn("Convert failed", result)
            self.assertEqual(out.read_bytes(), b"previous video")
            self.assertEqual({p.name for p in out.parent.iterdir()}, {path.name, out.name})

    def test_zero_exit_without_a_frame_reports_failure(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "source.mp4"
            path.touch()
            with patch("actions.file_processor.subprocess.run",
                       return_value=subprocess.CompletedProcess([], 0)):
                result = _process_video(path, "extract_frame", {"timestamp": "00:00:10"})
            self.assertIn("FFmpeg produced no output", result)
            self.assertEqual(list(path.parent.iterdir()), [path])

    def test_successful_conversion_replaces_output(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "source.mp4"
            path.touch()

            def successful_output(command, **kwargs):
                if command[-1] != "-version":
                    Path(command[-1]).write_bytes(b"successful conversion")
                return subprocess.CompletedProcess(command, 0)

            with patch("actions.file_processor.subprocess.run", side_effect=successful_output):
                result = _process_video(path, "convert", {})
            self.assertIn("Converted to MP4", result)
            self.assertEqual((path.parent / "source_converted.mp4").read_bytes(),
                             b"successful conversion")
