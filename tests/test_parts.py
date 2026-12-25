import csv, sys, tempfile, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import parts

def total(name, kit):
    return sum(int(r["qty"]) for r in parts.rows(ROOT / "inventory" / name) if r["kit"] == kit)

def check(*items):
    with tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False) as f:
        csv.writer(f).writerows([("part_id", "qty"), *items])
    try: return parts.check(f.name)
    finally: Path(f.name).unlink()

class T(unittest.TestCase):
    def test_intro_matches_43_on_box(self):
        self.assertEqual(total("electronics.csv", "intro") + total("bricks.csv", "intro"), 43)
    def test_expansion_brick_total(self):
        self.assertEqual(total("bricks.csv", "expansion"), 245)
    def test_ids_unique_within_kit(self):
        for n in ("electronics.csv", "bricks.csv"):
            k = [(r["part_id"], r["kit"]) for r in parts.rows(ROOT / "inventory" / n)]
            self.assertEqual(len(k), len(set(k)))
    def test_official_race_car_chassis_fits(self):
        self.assertEqual(check(("battery",1),("pulley-wheel-orange",4),("axle-pin-blue",4),("technic-brick-1x8-gray",2),("curved-slope-2x6-black",1),("led-rainbow",1))[0], [])
    def test_shortage_unknown_and_power_rules(self):
        self.assertTrue(check(("motor-n20", 3))[0])
        self.assertTrue(check(("chain", 1))[0])
        self.assertTrue(check(("battery", 1), ("usb-power", 1))[0])
        self.assertTrue(check(("speaker", 1))[0])
        self.assertTrue(check()[0])
    def test_disputed_part_warns(self):
        self.assertTrue(check(("led-1x2", 1))[1])
        self.assertFalse(check(("crossover", 1))[1])
        self.assertTrue(check(("crossover", 2))[0])

if __name__ == "__main__": unittest.main()
