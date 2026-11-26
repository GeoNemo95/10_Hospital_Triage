import unittest
from triage_system import TriageSystem

class TestTriageSystem(unittest.TestCase):
    def setUp(self) -> None:
        self.triage = TriageSystem()

    def test_patient_priority(self):
        self.triage.add_patient("Critical", 4)
        self.triage.add_patient("Minor", 1)
        self.triage.add_patient("Serious", 3)
        self.triage.add_patient("Life-Threatening", 5)
        self.triage.add_patient("Moderate", 2)

        self.assertEqual(self.triage.peek_next(), ("Life-Threatening", 5))
        self.assertEqual(self.triage.process_next(), ("Life-Threatening", 5))
        self.assertEqual(self.triage.process_next(), ("Critical", 4))
        self.assertEqual(self.triage.process_next(), ("Serious", 3))
        self.assertEqual(self.triage.process_next(), ("Moderate", 2))
        self.assertEqual(self.triage.process_next(), ("Minor", 1))
        self.assertTrue(self.triage.is_empty())

    def test_equal_severity(self):
        self.triage.add_patient("John", 3)
        self.triage.add_patient("Alex", 3)
        self.triage.add_patient("Bob", 5)

        self.assertEqual(self.triage.peek_next(), ("Bob", 5))
        self.assertEqual(self.triage.process_next(), ("Bob", 5))
        self.assertEqual(self.triage.process_next(), ("John", 3))
        self.assertEqual(self.triage.process_next(), ("Alex", 3))

    def test_peek_size(self):
        self.triage.add_patient("John", 3)
        self.triage.add_patient("Alex", 3)
        self.triage.add_patient("Bob", 5)

        self.assertEqual(self.triage.peek_next(), ("Bob", 5))
        self.assertEqual(self.triage.size(), (3))

    def test_empty_queue(self):
        self.assertEqual(self.triage.peek_next(), (None))
        self.assertEqual(self.triage.process_next(), (None))

    def test_invalid_name(self):
        with self.assertRaises(ValueError):
            self.triage.add_patient("", 3)
        self.assertTrue(self.triage.is_empty())

    def test_invalid_severity(self):
        with self.assertRaises(ValueError):
            self.triage.add_patient("John", 7)
        self.assertTrue(self.triage.is_empty())

    def test_size_after_removal(self):
        self.triage.add_patient("John", 3)
        self.triage.add_patient("Alex", 3)
        self.triage.add_patient("Bob", 5)

        self.triage.process_next()
        self.assertFalse(self.triage.is_empty())
        self.assertEqual(self.triage.size(), 2)

        self.triage.process_next()
        self.assertFalse(self.triage.is_empty())
        self.assertEqual(self.triage.size(), 1)

        self.triage.process_next()
        self.assertTrue(self.triage.is_empty())
        self.assertEqual(self.triage.size(), 0)

    def test_clear(self):
        self.triage.add_patient("John", 3)
        self.triage.add_patient("Alex", 3)

        self.triage.process_next()
        self.assertFalse(self.triage.is_empty())

        self.triage.clear()
        self.assertTrue(self.triage.is_empty())

        self.triage.add_patient("Bob", 5)
        self.assertFalse(self.triage.is_empty())
        self.assertEqual(self.triage.process_next(), ("Bob", 5))

if __name__ == "__main__":
    unittest.main()
