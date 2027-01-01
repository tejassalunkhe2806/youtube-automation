"""Local checks with no credentials or network requests."""
import base64
import io
import json
import unittest
from unittest.mock import patch

import short


class PreviewTests(unittest.TestCase):
    def test_offline_scene_order(self):
        self.assertEqual(len(short.COFFEE), 6)
        self.assertTrue(all(scene[1].strip() for scene in short.COFFEE))

    def test_ass_control_characters(self):
        self.assertEqual(short.clean("hello {world}\\n\n coffee"), "hello world coffee")

    def test_time_format(self):
        self.assertEqual(short.ts(61.25), "0:01:01.25")

    @patch("short.api", return_value={"steps": []})
    def test_missing_audio_stops_render(self, mock_api):
        with self.assertRaises(ValueError):
            short.speak("Test")
        mock_api.assert_called_once()

    @patch("short.api")
    def test_reject_unknown_format(self, mock_api):
        audio = {"type": "audio", "data": base64.b64encode(b"raw").decode()}
        mock_api.return_value = {"steps": [{"type": "model_output", "content": [audio]}]}
        with self.assertRaisesRegex(ValueError, "WAV"):
            short.speak("Test")

    @patch("short.api")
    @patch("short.urlopen")
    def test_no_evidence_stops_before_speech(self, feed, model):
        feed.return_value = io.BytesIO(b"<rss><channel><item><title>Test</title></item></channel></rss>")
        part = {"text": json.dumps({"skip": True})}
        model.return_value = {"candidates": [{"content": {"parts": [part]}}]}
        with self.assertRaisesRegex(SystemExit, "Insufficient evidence"):
            short.news()
        model.assert_called_once()


if __name__ == "__main__":
    unittest.main()
