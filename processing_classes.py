#---------------------------------------------------------------
# Title: Classes of processing data
# Description: A collection of classes and methods
# ChangeLog: (Who, When, What)
# Devon Ross, 12/2/2026, Created script
#---------------------------------------------------------------

# imports -------------------------------------------- #
import json
from presentation_classes import IO #import class from file
from data_classes import Employee #import class from file

# start of class -------------------------------------------- #

class FileProcessor:
    """
    A collection of functiosn that process the json file data

    ChangeLog: (Who, When, What)
        Devon Ross, 12/2/2026, Created class
    """

    @staticmethod
    def read_data_from_file(filename: str, employee_data: list):
        """
        This function reads data from json file

        ChangeLog: (Who, When, What)
            Devon Ross, 12/2/2026, Created function
        :param filename:
        :return:
        """

        #file = None
        try:
            file = open(filename, 'r')
            json_data = json.load(file)
            for row in json_data:
                employee_obj = Employee(first_name=row["FirstName"],
                                        last_name=row["LastName"],
                                        review_date=row["ReviewDate"],
                                        review_rating=row["ReviewRating"]
                                        )
                employee_data.append(employee_obj)
        except FileNotFoundError as e:
            IO.output_error_message(e.__str__())
        except Exception as e:
            IO.output_error_message("There was a non-specific error!", e)
        finally:
            file.close()


    @staticmethod
    def write_data_to_file(filename: str, employee_data: list):
        """ this function writes data to file

        ChangeLog: (Who, When, What)
        Devon Ross, 12/2/2026, Created class

        :param filename: string data as file name
        :param employee_data: list of dictionaries as employee data
        """

        json_employees = []
        for employee in employee_data:
            employee_dict = {"FirstName": employee.first_name,
                             "LastName": employee.last_name,
                             "ReviewDate": str(employee.review_date),
                             "ReviewRating": employee.review_rating}
            json_employees.append(employee_dict)

            file = open(filename, "w")
            json.dump(json_employees, file, indent=4)
            # check if a file object exists and is still open
            if file is not None and file.closed == False:
                file.close()

            print("The following data was saved to file!")
            for employee in employee_data:
                print(f"Employee {employee.first_name} {employee.last_name} recieved a rating of"
                      f" {employee.review_rating} on {employee.review_date}")
