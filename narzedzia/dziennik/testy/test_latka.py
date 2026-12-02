import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from latka import USUN, operacja, roznica, scal  # noqa: E402


class TestLatka(unittest.TestCase):
    def test_roznica_i_scalanie(self):
        stary = {"a": {"b": 1, "c": 2}, "l": [1, 2], "x": 1, "z": {"q": 1}}
        nowy = {"a": {"b": 3, "c": 2}, "l": [1, 2, 3], "y": 2, "z": {}}
        latka = roznica(stary, nowy)
        self.assertEqual(latka, {"a": {"b": 3}, "l": [1, 2, 3], "y": 2, "x": USUN, "z": {"q": USUN}})
        self.assertEqual(scal(stary, latka), nowy)

    def test_operacja(self):
        with tempfile.TemporaryDirectory() as t:
            k = Path(t)
            (k / "p.json").write_text(json.dumps({"wygenerowano": 1, "a": 1}), encoding="utf-8")
            self.assertEqual(operacja("p", katalog=k)["op"], "set")
            (k / "p.json").write_text(json.dumps({"wygenerowano": 2, "a": 1}), encoding="utf-8")
            self.assertEqual(operacja("p", katalog=k), {"brak_zmian": True})
            (k / "p.json").write_text(json.dumps({"wygenerowano": 3, "a": 2}), encoding="utf-8")
            self.assertEqual(operacja("p", katalog=k),
                             {"op": "merge", "path": "projekty/p", "data": {"wygenerowano": 3, "a": 2}})
            self.assertEqual(operacja("p", pelny=True, katalog=k)["op"], "set")


if __name__ == "__main__":
    unittest.main()
