import unittest
#pytest
#import inheritance
from inheritance import Region, State, UnionTerritory

# Assuming the classes Region, State, and UnionTerritory are defined in india.py
# from india import Region, State, UnionTerritory

class TestIndiaClasses(unittest.TestCase):

    def test_region_density(self):
        region = Region("Generic Region", 10, 1000)  # 10 million, 1000 sq km
        self.assertAlmostEqual(region.density(), 10000.0)

    def test_region_describe(self):
        region = Region("Generic Region", 5, 500)
        self.assertEqual(region.describe(), "Generic Region has 5 million people.")

    def test_state_inheritance(self):
        telangana = State("Telangana", 35, 112077, "Hyderabad")
        # Check overridden describe method
        self.assertIn("Capital: Hyderabad", telangana.describe())
        # Check density calculation inherited from Region
        self.assertGreater(telangana.density(), 0)

    def test_state_famous_food(self):
        punjab = State("Punjab", 30, 50362, "Chandigarh")
        self.assertEqual(punjab.famous_food(), "Makki di Roti & Sarson da Saag")

        unknown = State("UnknownState", 1, 1000, "UnknownCity")
        self.assertEqual(unknown.famous_food(), "Varied cuisine")

    def test_union_territory_inheritance(self):
        delhi = UnionTerritory("Delhi", 19, 1484, "Lieutenant Governor")
        # Check overridden describe method
        self.assertIn("Union Territory", delhi.describe())
        # Check density calculation inherited from Region
        self.assertGreater(delhi.density(), 0)

if __name__ == "__main__":
    unittest.main()
