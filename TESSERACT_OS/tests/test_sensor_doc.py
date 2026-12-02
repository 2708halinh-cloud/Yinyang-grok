import json
import unittest
from pathlib import Path

DOC = Path(__file__).resolve().parents[1] / "runtime" / "config" / "sensor_doc.json"


class Sensor(unittest.TestCase):
    def test_hai_duong_khong_gop_khoa(self) -> None:
        doc = json.loads(DOC.read_text(encoding="utf-8"))
        self.assertEqual(doc["module"]["lines"], 3)
        self.assertTrue(doc["mainboard"]["hwinfo"])
        self.assertFalse(doc["mainboard"]["licenseStatusInFile"])
        self.assertNotIn("3V66T", DOC.read_text(encoding="utf-8"))
        self.assertNotEqual(doc["online"]["deviceId"], doc["offline"][0]["deviceId"])


if __name__ == "__main__":
    unittest.main()
