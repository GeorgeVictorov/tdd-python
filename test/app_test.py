import unittest
from unittest.mock import patch
from app import Banking


class BankingAppTest(unittest.TestCase):
    def setUp(self):
        self.app = Banking()

    def test_banking_credit_method_returns_correct_result(self):
        self.assertEqual(self.app.credit(1000), 1000)

    def test_banking_credit_method_bad_input(self):
        self.assertRaises(AssertionError, self.app.credit, "100")

    def test_banking_credit_method_empty_input(self):
        self.assertRaises(AssertionError, self.app.credit, None)

    def test_banking_debit_method_returns_correct_result(self):
        self.app.credit(1000)
        self.assertEqual(self.app.debit(300), 700)

    def test_banking_debit_method_negative_input(self):
        self.assertRaises(AssertionError, self.app.debit, -100)

    @patch('app.Banking.credit', return_value=1700)
    def test_credit(self, credit):
        self.assertEqual(credit(700), 1700)


if __name__ == '__main__':
    unittest.main()
