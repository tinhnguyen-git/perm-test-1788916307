import unittest
import feature

class FeatureTest(unittest.TestCase):
    def test_available_functions(self):
        if hasattr(feature, "alpha"):
            self.assertEqual(feature.alpha(), 1, "REPAIR_FIXTURE_001")
        if hasattr(feature, "beta"):
            self.assertEqual(feature.beta(), 2)
