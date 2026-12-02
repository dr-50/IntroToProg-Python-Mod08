# ------------------------------------------------------------------------------------------------- #
# Title: Assignment08-Starter files
# # Description: A collection of classes for managing the application
# ChangeLog: (Who, When, What)
# Devon Ross, 12/2/2026,Created Script
# ------------------------------------------------------------------------------------------------- #

# imports -------------------------------------------- #
import json
from presentation_classes import *  #import classes from file
from processing_classes import *   #import classes from file

# variables -------------------------------------------- #
employees: list = [] # a table of employees data
menu_choice = ""

# Data -------------------------------------------- #
FILE_NAME: str = 'EmployeeRatings.json'

MENU: str = '''
---- Employee Ratings ------------------------------
  Select from the following menu:
    1. Show current employee rating data.
    2. Enter new employee rating data.
    3. Save data to a file.
    4. Exit the program.
--------------------------------------------------
'''
FileProcessor.read_data_from_file(FILE_NAME, employees)


while True:

    #present menu
    IO.output_menu(menu=MENU)
    #store user selection and validate
    menu_choice = IO.input_menu_choice()

    #Present current data
    if menu_choice == "1":
        IO.output_employee_data(employees)
        continue

    #User input of employee data
    elif menu_choice == "2":
        IO.input_employee_data(employees)
        continue

    #Save current data
    elif menu_choice == "3":
        FileProcessor.write_data_to_file(FILE_NAME, employees)
        continue

    #Stop loop
    elif menu_choice == "4":
        break

#print end of program message
print("End of program. \n Thank you!")
