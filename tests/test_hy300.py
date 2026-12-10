import unittest
from unittest.mock import patch, Mock
from tools import hy300

class Tests(unittest.TestCase):
    @patch("tools.hy300.subprocess.run")
    def test_read_only_status(self, run):
        run.side_effect = [Mock(stdout=hy300.BOARD)] + [Mock(stdout="60")] * len(hy300.READS)
        result = hy300.status("adb", "test-device")
        self.assertEqual(result["board"], hy300.BOARD)
        self.assertEqual(result["frame_rate"], "60")
        for call in run.call_args_list:
            command = call.args[0]
            self.assertEqual(command[:4], ["adb", "-s", "test-device", "shell"])
            self.assertIn(command[4], ("getprop", "cat"))

    @patch("tools.hy300.subprocess.run")
    def test_wrong_board_stops(self, run):
        run.return_value = Mock(stdout="other-board")
        with self.assertRaises(ValueError):
            hy300.status("adb", "test-device")
        self.assertEqual(run.call_count, 1)

    @patch("tools.hy300.subprocess.run")
    def test_unexpected_values_not_exported(self, run):
        run.side_effect = [Mock(stdout=hy300.BOARD)] + [Mock(stdout="unexpected private data")] * len(hy300.READS)
        result = hy300.status("adb", "test-device")
        self.assertTrue(all(result[k] is None for k in hy300.READS))

    @patch("tools.hy300.subprocess.run")
    def test_preview_does_not_access_device(self, run):
        with patch("sys.argv", ["hy300.py", "--device", "test-device", "preview", "cinema"]):
            self.assertEqual(hy300.main(), 0)
        run.assert_not_called()

if __name__ == "__main__":
    unittest.main()
