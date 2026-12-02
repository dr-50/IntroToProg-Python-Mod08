from datetime import date, datetime

# start of class -------------------------------------------- #
class Person:
    """
    A class to represent an employee

    ChangeLog: (Who, When, What)
    Devon Ross, 12/2/2026, Created class

    Properties:
    - first_name: string data as first name
    - last_name: string data as last name
    """
    first_name: str = ""
    last_name: str = ""

    def __init__(self, first_name: str = "", last_name: str = ""):
        self.first_name = first_name
        self.last_name = last_name

    @property
    def first_name(self):
        return self.__first_name.title()

    @first_name.setter
    def first_name(self, value: str):
        if value.isalpha() or value == "":
            self.__first_name = value
        else:
            raise ValueError("Invalid last name. Name should not contain numbers")


    @property
    def last_name(self):
        return self.__last_name.title()

    @last_name.setter
    def last_name(self, value: str):
        if value.isalpha() or value == "":
            self.__last_name = value
        else:
            raise ValueError("Invalid last name. Name should not contain numbers")

    def __str__(self):
        return f"{self.first_name},{self.last_name}"

class Employee(Person):
    """
    A class to represent an employee inheriting from Person

    ChangeLog: (Who, When, What)
    Devon Ross, 12/2/2026, Created class

    Properties:
    - first_name: string data as first name
    - last_name: string data as last name
    - review_date: string data as review_date
    - review_rating: int data as review_rating
    """
    def __init__(self, first_name: str = "", last_name: str = "", review_date: str = "1900-01-01", review_rating: int =
    3):
        super().__init__(first_name, last_name)
        self.review_date = str(review_date)
        self.review_rating = review_rating

    @property
    def review_date(self):
        return self.__review_date.title()

    @review_date.setter
    def review_date(self, value: str):
        if not datetime.strptime(value, "%Y-%m-%d").date():
            raise ValueError("Employee review date must be valid date format")
        if value.strip() == "":
            raise ValueError("Employee review date must not be blank")
        else:
            self.__review_date = value

    @property
    def review_rating(self):
        return self.__review_rating

    @review_rating.setter
    def review_rating(self, value: str):
        if value not in [1, 2, 3, 4, 5]:
            raise ValueError("Invalid review_rating")
        else:
            self.__review_rating = value

    def __str__(self):
        return f"{self.first_name},{self.last_name},{self.review_date},{self.review_rating}"