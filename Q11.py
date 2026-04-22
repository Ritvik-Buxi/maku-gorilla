"""
Write a program to read details of student for result preparation.
Incorporate all possible exception-handling codes such as ValueError, IndexError, ZeroDivisionError, 
user-defined exceptions etc.
"""


# User-defined exception for invalid marks
class InvalidMarksError(Exception):
    def __init__(self, message):
        super().__init__(message)


def read_student_details():
    try:
        # Read student name
        name = input("Enter student name: ")
        if not name.strip():
            raise ValueError("Name cannot be empty.")

        # Read roll number
        roll_number = input("Enter roll number: ")
        if not roll_number.strip():
            raise ValueError("Roll number cannot be empty.")

        # Read marks for 3 subjects
        marks_input = input("Enter marks for 3 subjects separated by space: ")
        marks_str_list = marks_input.split()

        # Raise IndexError if marks for less or more than 3 subjects provided
        if len(marks_str_list) != 3:
            raise IndexError("Exactly 3 subject marks must be entered.")

        marks = []
        for mark_str in marks_str_list:
            mark = int(mark_str)  # can raise ValueError
            if mark < 0 or mark > 100:
                raise InvalidMarksError(f"Mark {mark} out of valid range (0-100).")
            marks.append(mark)

        # Calculate average marks - ZeroDivisionError should not occur as 3 marks are guaranteed
        average = sum(marks) / len(marks)

        print(f"\nStudent Details:")
        print(f"Name: {name}")
        print(f"Roll Number: {roll_number}")
        print(f"Marks: {marks}")
        print(f"Average Marks: {average:.2f}")

    except ValueError as ve:
        print(f"ValueError: {ve}")
    except IndexError as ie:
        print(f"IndexError: {ie}")
    except ZeroDivisionError as zde:
        print(f"ZeroDivisionError: {zde}")
    except InvalidMarksError as ime:
        print(f"InvalidMarksError: {ime}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


if __name__ == "__main__":
    read_student_details()
