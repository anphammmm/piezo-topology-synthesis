import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))


class SetAsideTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name) / "bench2"
        for sp in ("P1", "P2"):
            for v in ("full", "hinted"):
                d = self.root / sp / v / "seed1"
                d.mkdir(parents=True)
                (d / "outcome.json").write_text("{}")
                (self.root / f"{sp}-{v}-seed1.log").write_text("log")

    def tearDown(self):
        self.tmp.cleanup()

    def test_moves_one_variant_with_logs_and_nothing_else(self):
        from set_aside import set_aside
        dest = Path(self.tmp.name) / "old"
        moved = set_aside(self.root, "full", dest)
        self.assertEqual(sorted(moved), ["P1", "P2"])
        for sp in ("P1", "P2"):
            self.assertFalse((self.root / sp / "full").exists())
            self.assertTrue((dest / sp / "full" / "seed1" / "outcome.json").exists())
            self.assertTrue((dest / f"{sp}-full-seed1.log").exists())
            self.assertTrue((self.root / sp / "hinted" / "seed1").exists())
            self.assertTrue((self.root / f"{sp}-hinted-seed1.log").exists())

    def test_refuses_existing_destination(self):
        from set_aside import set_aside
        dest = Path(self.tmp.name) / "old"
        (dest / "P1" / "full").mkdir(parents=True)
        with self.assertRaises(FileExistsError):
            set_aside(self.root, "full", dest)
        self.assertTrue((self.root / "P1" / "full" / "seed1").exists())


if __name__ == "__main__":
    unittest.main()
