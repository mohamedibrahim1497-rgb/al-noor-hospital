import unittest
from main import *


class TestHospital(unittest.TestCase):
    def test_factory(self):
        factory = EmergencyFactory()
        emergency = factory.create_emergency("2", 1, "Ali", 3)
        self.assertEqual(emergency.department, "Intensive Care Unit")

    def test_wrong_choice(self):
        factory = EmergencyFactory()
        self.assertIsNone(factory.create_emergency("9", 1, "Ali", 3))

    def test_priority(self):
        self.assertEqual(ICUPriority().calculate(3), 6)
        self.assertEqual(EmergencyWardPriority().calculate(3), 5)
        self.assertEqual(GeneralPriority().calculate(3), 3)

    def test_resolve(self):
        hospital = Hospital()
        hospital.add_request("1", "Ali", 4)
        self.assertTrue(hospital.resolve_request(1))
        self.assertEqual(hospital.requests[0].status, "Resolved")


if __name__ == "__main__":
    unittest.main()