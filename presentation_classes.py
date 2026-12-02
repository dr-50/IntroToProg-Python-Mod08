#---------------------------------------------------------------
# Title: Classes of presenting data
# Description: A collection of classes and methods
# ChangeLog: (Who, When, What)
# Devon Ross, 12/2/2026, Created script
#---------------------------------------------------------------

# imports -------------------------------------------- #
from datetime import date, datetime
from data_classes import Employee

# start of class -------------------------------------------- #
class IO:
    """
    A collection of functions that handle input output

    ChangeLog: (Who, When, What)
    Devon Ross, 12/2/2026, Created class

    """

    @staticmethod
    def output_menu(menu: str):
        """this function displays menu
        :return: none
        """
        print(menu)
        print() # extra space for UI

    @staticmethod
    def input_menu_choice():
        """This function accepts user menu selection

        :return: string number as choice
        """
        choice = "0"
        try:
            choice = input("Please select a menu option: ")
            if choice not in ("1", "2", "3", "4"):
                raise Exception("Please choose only 1, 2, 3, or 4")
        except Exception as e:
            IO.output_menu(e.__str__())
        return choice


    @staticmethod
    def output_error_message(message: str, error: Exception = None):
        """This function prints error messages

        :param message: error message
        :param error: Exception
        """
        print(message, end="\n\n")
        if error is not None:
            print("-- Technical Error Message --")
            print(error, error.__doc__, type(error), sep="\n")

    @staticmethod
    def output_employee_data(employee_data: list):
        """This function prints employee data

        :param employee_data: list of dictionaries as employee data
        """
        print("-" * 50) #print 50 - for UI presentation
        for employee in employee_data:
            print(f"{employee.first_name},{employee.last_name},{employee.review_date},{employee.review_rating}")


    @staticmethod
    def input_employee_data(employee_data: list):
        """This function accepts employee data and appends them to employee list

        :param employee_data: list of dictionaries as employee data
        """

        try:
            #collect user inputs
            employee_first_name = input("Enter employee first name: ")
            if not employee_first_name.strip():
                raise ValueError("Employee first name cannot be empty")
            if not employee_first_name.isalpha():
                raise ValueError("Employee first name must be a letter")

            employee_last_name = input("Enter employee last name: ")
            if not employee_last_name.strip():
                raise ValueError("Employee last name cannot be empty")
            if not employee_last_name.isalpha():
                raise ValueError("Employee last name must be a letter")

            employee_review_date = input("Enter employee review_date (yyyy-mm-dd): ")
            if not employee_review_date.strip():
                raise ValueError("Employee review date cannot be empty")
            if not datetime.strptime(employee_review_date, "%Y-%m-%d").date():
                raise ValueError("Employee review date must be valid date format")

            employee_review_rating = input("Enter employee review_rating: ")
            if not employee_review_rating.strip():
                raise ValueError("Employee review_rating cannot be empty")
            if not int(employee_review_rating):
                raise ValueError("Employee review_rating must be a number")
            if not int(employee_review_rating) in [1,2,3,4,5]:
                raise ValueError("Employee review_date must be 1, 2, 3, 4, 5")

            employee_data_row = {"FirstName": employee_first_name,
                                 "LastName": employee_last_name,
                                 "ReviewDate": employee_review_date,
                                 "ReviewRating": employee_review_rating}
            employee_obj = Employee(first_name=employee_data_row["FirstName"],
                                    last_name=employee_data_row["LastName"],
                                    review_date=employee_data_row["ReviewDate"],
                                    review_rating=int(employee_data_row["ReviewRating"])
                                    )
            employee_data.append(employee_obj)
        except ValueError as e:
            IO.output_error_message(e.__str__())
        except Exception as e:
            IO.output_error_message("There was a non-specific error!", e)

