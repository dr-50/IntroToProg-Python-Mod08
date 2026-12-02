#---------------------------------------------------------------
# Title: Test processing classes
# Description: A collection of tests for the data_classes classes
# ChangeLog: (Who, When, What)
# Devon Ross, 12/2/2026, Created script
#---------------------------------------------------------------

# imports -------------------------------------------- #
import unittest
from data_classes import Person, Employee

# classes -------------------------------------------- #
class TestPerson(unittest.TestCase):

    # Test constructor
    def test_person_init(self):
        person = Person("Test", "Mctest")
        self.assertEqual(person.first_name, "Test")
        self.assertEqual(person.last_name, "Mctest")

    # test first and last name validations
    def test_person_invalid_name(self):
        with self.assertRaises(ValueError):
            person = Person("123", "Mctest")
        with self.assertRaises(ValueError):
            person = Person("Test", "123")

    # Tests the __str__()
    def test_person_str(self):
        person = Person("Test", "Mctest")
        self.assertEqual(str(person), "Test,Mctest")


class TestEmployee(unittest.TestCase):

    def test_employee_init(self):
        employee = Employee("Test", "Mctest", "2025-01-03", 4)
        self.assertEqual(employee.first_name, "Test")
        self.assertEqual(employee.last_name, "Mctest")
        self.assertEqual(employee.review_date, "2025-01-03")
        self.assertEqual(employee.review_rating, 4)

    def test_employee_review_date(self):
        with self.assertRaises(ValueError):
            employee = Employee("Test", "Mctest", "25-01-03", 4)

    def test_employee_review_rating(self):
        with self.assertRaises(ValueError):
            employee = Employee("Test", "Mctest", "2025-01-03", '10')

if __name__ == "__main__":
    unittest.main()