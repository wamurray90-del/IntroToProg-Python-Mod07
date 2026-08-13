# ------------------------------------------------------------------------------------------ #
# Title: Assignment07
# Desc: This assignment demonstrates using data classes
# with structured error handling
# Change Log: (Who, When, What)
#   BMurray,08/11/2026,Created Script
# ------------------------------------------------------------------------------------------ #

# Import the JSON Module

import json

# Define the Data Constants

MENU: str = """
---- Course Registration Program ----
  Select from the following menu:  
  
    1. Register a Student for a Course.
    2. Show current data.  
    3. Save data to a file.
    4. Exit the program.

----------------------------------------- 
"""

FILE_NAME: str = "Enrollments.json"

# Define the Data Variables

students: list = []  # a table of student data
menu_choice: str = ""  # Hold the choice made by the user.

# Processing --------------------------------------- #

class FileProcessor:

    @staticmethod
    def read_data_from_file(file_name: str, student_data: list):
        """
        Reads student enrollment data from a JSON file and converts each record
        into a Student object.

        Args:
            file_name (str): The name of the JSON file to read.

        Returns:
            list[Student]: A list of Student objects created from the file data.

        Notes:
            - If the file cannot be read or parsed, an error message is displayed
              and an empty list is returned.
            - The method expects each JSON record to contain FirstName, LastName,
              and CourseName keys.
        """

        student_objects = []
        file = None

        try:
            # Get a list of dictionary rows from the data file
            file = open(file_name, "r")
            json_students = json.load(file)

            # Convert the list of dictionary rows into a list of Student objects
            # convert dictionary data to Student data
            for row in json_students:
                student_obj = Student(first_name=row["FirstName"],
                                      last_name=row["LastName"],
                                      course_name=row["CourseName"])
                student_data.append(student_obj)

        except Exception as e:
            IO.output_error_messages(message="Error: There was a problem with reading the file.", error=e)

        finally:
            if file is not None and file.closed == False:
                file.close()

        return student_data

    @staticmethod
    def write_data_to_file(file_name: str, student_data: list):
        """
        Writes student enrollment data to a JSON file.

        Args:
            file_name (str): The name of the JSON file to write to.
            student_data (list): A list containing Student objects or dictionaries.

        Returns:
            None

        Notes:
            - Student objects are converted to dictionaries before writing.
            - Displays a confirmation of the saved data.
            - If the file cannot be written, an error message is displayed.
        """

        file = None

        try:
            file = open(file_name, "w")
            json.dump([{"FirstName": s.first_name, "LastName": s.last_name, "CourseName": s.course_name}
                    if isinstance(s, Student)
                    else s
                    for s in student_data],file, indent=2)

            IO.output_student_courses(student_data=student_data)
        except Exception as e:
            message = "Error: There was a problem with writing to the file.\n"
            message += "Please check that the file is not open by another program."
            IO.output_error_messages(message=message,error=e)
        finally:
            if file is not None and file.closed == False:
                file.close()

# Presentation --------------------------------------- #
class IO:

    @staticmethod
    def output_error_messages(message: str, error: Exception = None):
        """
        Displays a user-friendly error message and, optionally, technical details.

        Args:
            message (str): The main error message to display.
            error (Exception, optional): The underlying exception to show details for.

        Returns:
            None
        """

        print(message, end="\n\n")
        if error is not None:
            print("-- Technical Error Message -- ")
            print(error, error.__doc__, type(error), sep="\n")

    @staticmethod
    def output_menu(menu: str):
        """
        Displays the program's main menu to the user.

        Args:
            menu (str): The menu text to display.

        Returns:
            None
        """

        print()  # Adding extra space to make it look nicer.
        print(menu)
        print()  # Adding extra space to make it look nicer.

    @staticmethod
    def input_menu_choice():
        """
        Prompts the user for a menu choice and validates the input.

        Returns:
            str: The validated menu choice (one of '1', '2', '3', or '4').

        Notes:
            - If the user enters an invalid choice, an error message is shown and
              '0' is returned.
        """

        choice = "0"
        try:
            choice = input("Enter your menu choice number: ")
            if choice not in ("1","2","3","4"):  # Note these are strings
                raise Exception("Please, choose only 1, 2, 3, or 4")
        except Exception as e:
            IO.output_error_messages(e.__str__())  # Not passing e to avoid the technical message

        return choice

    @staticmethod
    def output_student_courses(student_data: list):
        """
        Displays all registered students and their associated courses.

        Args:
            student_data (list): A list of Student objects.

        Returns:
            None
        """

        print("-" * 50)
        for student in student_data:
            print(str(student))
        print("-" * 50)

    @staticmethod
    def input_student_data(student_data: list):
        """
        Prompts the user for student information, validates the input, and adds
        a new Student object to the provided list.

        Args:
            student_data (list): The list to append the new Student object to.

        Returns:
            list: The updated list containing the new student.

        Raises:
            ValueError: If the user enters invalid name or course data.
        """

        try:
            student_first_name = input("Enter the student's first name: ")
            if not student_first_name.isalpha():
                raise ValueError("The first name should not contain numbers.")
            student_last_name = input("Enter the student's last name: ")
            if not student_last_name.isalpha():
                raise ValueError("The last name should not contain numbers.")
            course_name = input("Please enter the name of the course: ")
            if course_name.strip() == "":
                raise ValueError("Course name cannot be empty.")

            student = Student(first_name=student_first_name,
                       last_name=student_last_name,
                       course_name=course_name)

            student_data.append(student)
            print()
            print(f"You have registered {student_first_name} {student_last_name} for {course_name}.")
        except ValueError as e:
            IO.output_error_messages(message="One of the values was not the correct type of data!", error=e)
        except Exception as e:
            IO.output_error_messages(message="Error: There was a problem with your entered data.", error=e)
        return student_data

class Person:
    """
    Represents a person with a first and last name, including validation and
    formatted output behavior.
    """

    def __init__(self, first_name: str = "", last_name: str = ""):
        self.first_name = first_name
        self.last_name = last_name

    @property  # (Use this decorator for the getter or accessor)
    def first_name(self):
        """
        Gets the person's first name in title-case format.

        Returns:
            str: The formatted first name.
        """
        return self.__first_name.title()  # formatting code

    @first_name.setter
    def first_name(self, value: str):
        """
        Sets the person's first name after validating it contains only alphabetic
        characters or is an empty string.

        Args:
            value (str): The first name to assign.

        Raises:
            ValueError: If the name contains non-alphabetic characters.
        """
        if value.isalpha() or value == "":  # is character or empty string
            self.__first_name = value
        else:
            raise ValueError("The first name should not contain numbers.")

    @property
    def last_name(self):
        """
        Gets the person's last name in title-case format.

        Returns:
             str: The formatted last name.
        """
        return self.__last_name.title()  # formatting code

    @last_name.setter
    def last_name(self, value: str):
        """
        Sets the person's last name after validating it contains only alphabetic
        characters or is an empty string.

        Args:
            value (str): The last name to assign.

        Raises:
            ValueError: If the name contains non-alphabetic characters.
        """
        if value.isalpha() or value == "":  # is character or empty string
            self.__last_name = value
        else:
            raise ValueError("The last name should not contain numbers.")

    def __str__(self):
        return f'{self.first_name},{self.last_name}'

class Student(Person):
    """
    Represents a student enrolled in a course, extending the Person class
    with course-specific information.
    """

    def __init__(self, first_name: str = "", last_name: str = "", course_name: str = ""):
        super().__init__(first_name=first_name, last_name=last_name)
        self.course_name = course_name

    @property
    def course_name(self):
        """
        Gets the name of the course the student is enrolled in.

        Returns:
            str: The course name.
        """
        return self.__course_name

    @course_name.setter
    def course_name(self, value: str):
        """
        Sets the student's course name.

        Args:
            value (str): The course name to assign.

        Returns:
            None
        """
        if value.strip() == "":
            raise ValueError("Course name cannot be empty.")
        self.__course_name = value

    def __str__(self):
        """
        Returns a comma-separated string representation of the student's full
        enrollment record.

        Returns:
            str: The formatted student record.
        """
        return f"{self.first_name},{self.last_name},{self.course_name}"

# Start of main body

# When the program starts, read the file data into a list of lists (table)
# Extract the data from the file

students = FileProcessor.read_data_from_file(file_name=FILE_NAME, student_data=[])

# Present and Process the data

while (True):

    # Present the menu of choices
    IO.output_menu(menu=MENU)

    menu_choice = IO.input_menu_choice()

    # Input user data
    if menu_choice == "1":  # This will not work if it is an integer!
        students = IO.input_student_data(student_data=students)
        continue

    # Present the current data
    elif menu_choice == "2":
        IO.output_student_courses(students)
        continue

    # Save the data to a file
    elif menu_choice == "3":
        FileProcessor.write_data_to_file(file_name=FILE_NAME, student_data=students)
        continue

    # Stop the loop
    elif menu_choice == "4":
        break  # out of the loop
    else:
        print("Please only choose option 1, 2, 3, or 4")

print("Program Ended")