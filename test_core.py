import unittest
from core import split_sentences, safety_reminders, demo_explanation

class ClearStepCoreTests(unittest.TestCase):
    def test_split_sentences(self):
        self.assertEqual(split_sentences("Hello. World!"), ["Hello.", "World!"])
    def test_empty_input(self):
        self.assertIn("No readable sentences", demo_explanation("", "Short summary"))
    def test_payment_reminder(self):
        self.assertTrue(any("payment" in r.lower() for r in safety_reminders("Please pay this invoice.")))
    def test_demo_is_labelled(self):
        self.assertIn("demo mode", demo_explanation("Notice text.", "Simple explanation").lower())
    def test_checklist(self):
        self.assertIn("Confirm the sender", demo_explanation("Any message", "Checklist of next steps"))

if __name__ == "__main__":
    unittest.main()
