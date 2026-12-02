#---------------------------------------------------------------
# Title: Test processing classes
# Description: A collection of tests for the presentation classes
# ChangeLog: (Who, When, What)
# Devon Ross, 12/2/2026, Created script
#---------------------------------------------------------------

# imports-------------------------------------
import unittest
from unittest.mock import patch
from presentation_classes import IO

# classes-------------------------------------
class TestIO(unittest.TestCase):
    def setUp(self):
        self.employee_data = []

    # Test valid user input for menu choice
    def test_menu_choice(self):
        with patch('builtins.input', return_value='1'):
            choice = IO.input_menu_choice()
            self.assertEqual(choice, '1')

    #Test input of student data
    def test_input_employee_data(self):
        # Simulate user input for employee data
        with patch('builtins.input', side_effect=['Test','Tests', '2026-12-1', '4']):
            IO.input_employee_data(self.employee_data)
            self.assertEqual(self.employee_data[0].first_name, 'Test')
            self.assertEqual(self.employee_data[0].last_name, 'Tests')
            self.assertEqual(self.employee_data[0].review_date, '2026-12-1')
            self.assertEqual(self.employee_data[0].review_rating, 4)


if __name__ == '__main__':
    unittest.main()