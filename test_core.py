# Created and owned by Shoukhin.
import unittest,json,copy,tempfile
from pathlib import Path
from core import run
E=json.loads(Path(__file__).with_name("example.json").read_text())
class Tests(unittest.TestCase):
    def test_warning(self):
        self.assertEqual(run(E)["worst"],"warning")
    def test_critical(self):
        d=copy.deepcopy(E);d["sensors"][0]["temperature_mc"]=85000;self.assertEqual(run(d)["worst"],"critical")
    def test_unknown(self):
        self.assertEqual(run(dict(E,sensors=[]))["worst"],"unknown")
    def test_unavailable(self):
        self.assertEqual(run(E)["counts"]["unavailable"],1)
    def test_threshold(self):
        self.assertRaises(ValueError,run,dict(E,warning_mc=85000))
    def test_duplicate(self):
        self.assertRaises(ValueError,run,dict(E,sensors=E["sensors"]*2))
    def test_fixture_collection(self):
        from core import collect
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"thermal_zone0";p.mkdir();(p/"temp").write_text("42000");self.assertEqual(collect(Path(d)),[dict(id="thermal_zone0",temperature_mc=42000)])
    def test_live_shape(self):
        from core import collect;self.assertIsInstance(collect(),list)
