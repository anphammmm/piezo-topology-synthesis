import io
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

from piezo_synth.records import RunRecorder


class _Cp1252Out(io.TextIOWrapper):
    pass


class ConsoleEncodingTest(unittest.TestCase):
    def test_log_survives_a_console_that_cannot_encode_the_message(self):
        raw = io.BytesIO()
        out = io.TextIOWrapper(raw, encoding="cp1252", errors="strict")
        with tempfile.TemporaryDirectory() as d, redirect_stdout(out):
            RunRecorder(Path(d)).log("model", "ERROR H\u1ec7 th\u1ed1ng qu\u00e1 t\u1ea3i")
            out.flush()
        self.assertIn(b"ERROR H", raw.getvalue())


if __name__ == "__main__":
    unittest.main()
