#---------------------------------------------------------------
# Title: Test processing classes
# Description: A collection of tests for the processing classes
# ChangeLog: (Who, When, What)
# Devon Ross, 12/2/2026, Created script
#---------------------------------------------------------------

# imports ---------------------------------------
import unittest
import tempfile
import json
import data_classes as data
from processing_classes import FileProcessor

# classes ---------------------------------------
class TestFileProcessor(unittest.TestCase):
    def setUp(self):
        # Temp file for testing
        self.temp_file = tempfile.NamedTemporaryFile(delete=False)
        self.temp_file_name = self.temp_file.name
        self.employee_data = []

    def tearDown(self):
        #clean up and delete the temp file
        self.temp_file.close()

    def test_read_data_from_file(self):
        #create some sample data and write it to the temp file
        sample_data = [
            {"FirstName": "John", "LastName": "Doe", "ReviewDate": "2026-12-02", "ReviewRating": 4}
        ]

        with open(self.temp_file_name, "w") as f:
            json.dump(sample_data, f)

        # Call the read_data_from_file method and check expected return
        FileProcessor.read_data_from_file(self.temp_file_name, self.employee_data)

        #Assert that the employee_data list contains the expected results
        self.assertEqual(self.employee_data[0].first_name, "John")
        self.assertEqual(self.employee_data[0].last_name, "Doe")
        self.assertEqual(self.employee_data[0].review_date, "2026-12-02")
        self.assertEqual(self.employee_data[0].review_rating, 4)

    def test_write_data_to_file(self):
        #create sample employee data
        sample_employees = [
            data.Employee(first_name="John", last_name="Doe", review_date="2026-12-02", review_rating=4)
        ]

        #call the write_data_to_file method to write the data to the temp file
        FileProcessor.write_data_to_file(self.temp_file_name, sample_employees)

        #read data from temp file to confirm matching
        with open(self.temp_file_name, "r") as f:
            file_content = json.load(f)

        self.assertEqual(file_content[0]["FirstName"], "John")
        self.assertEqual(file_content[0]["LastName"], "Doe")
        self.assertEqual(file_content[0]["ReviewDate"], "2026-12-02")
        self.assertEqual(file_content[0]["ReviewRating"], 4)

if __name__ == "__main__":
    unittest.main()