import unittest
from pathlib import Path
from doctor import validate

class DoctorTests(unittest.TestCase):
    def test_sample(self):
        issues = validate(Path(__file__).with_name("sample.csv"))
        self.assertEqual(len(issues), 3)
        self.assertEqual([i["row"] for i in issues], [3, 3, 4])

if __name__ == "__main__":
    unittest.main()
