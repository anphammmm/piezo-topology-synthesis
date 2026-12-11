import tempfile
import unittest
from pathlib import Path

from piezo_synth.ltspice_local import local_backend, parse_log

LOG = """LTspice 24.1.9 for Windows
Circuit: * circuit

vavg: AVG(v(out))=2.01234 FROM 0.7 TO 0.8
vpp: PP(v(out))=0.0123 FROM 0.7 TO 0.8
vmax: MAX(v(out))=3.31 FROM 0 TO 0.8
tup: time=0.1234 AT 0.1234
Measurement "pext" FAILED!
pload: AVG(v(out)*v(out)/330000)=1.2e-05 FROM 0.7 TO 0.8

Total elapsed time: 1.2 seconds.
"""


class ParseLogTest(unittest.TestCase):
    def test_values_and_failed_measurements(self):
        m = parse_log(LOG)
        self.assertAlmostEqual(m["vavg"], 2.01234)
        self.assertAlmostEqual(m["tup"], 0.1234)
        self.assertAlmostEqual(m["pload"], 1.2e-05)
        self.assertIsNone(m["pext"])

    def test_utf16_log_bytes(self):
        m = parse_log(LOG.encode("utf-16-le"))
        self.assertAlmostEqual(m["vmax"], 3.31)


class LocalBackendTest(unittest.TestCase):
    def test_writes_netlist_runs_batch_and_reads_log(self):
        calls = []

        def run(args, timeout, cwd):
            calls.append((args, timeout))
            Path(cwd, "circuit.log").write_text(LOG, encoding="utf-8")
            return 0

        with tempfile.TemporaryDirectory() as d:
            be = local_backend(exe="C:/LTspice/LTspice.exe", run=run)
            r = be("* circuit\n.end\n", d, 30.0)
            self.assertTrue(r.ok)
            self.assertAlmostEqual(r.meas["vpp"], 0.0123)
            self.assertTrue(Path(d, "circuit.net").exists())
            self.assertEqual(calls[0][0][:2], ["C:/LTspice/LTspice.exe", "-b"])

    def test_missing_log_is_a_failure(self):
        with tempfile.TemporaryDirectory() as d:
            be = local_backend(exe="x.exe", run=lambda args, timeout, cwd: 1)
            r = be("* c\n.end\n", d, 5.0)
            self.assertFalse(r.ok)
            self.assertIn("no log", r.error)

    def test_timeout_is_a_failure(self):
        def run(args, timeout, cwd):
            raise TimeoutError("took too long")
        with tempfile.TemporaryDirectory() as d:
            r = local_backend(exe="x.exe", run=run)("* c\n.end\n", d, 1.0)
            self.assertFalse(r.ok)
            self.assertIn("timeout", r.error.lower())


if __name__ == "__main__":
    unittest.main()
