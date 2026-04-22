# Test the Time class from Q10.py
from Q10 import Time
def test_time_valid():
    try:
        t = Time(12, 30)
        print("Valid Time:", t)
    except ValueError as e:
        print("Error:", e)
def test_time_invalid_hours():
    try:
        t = Time(25, 30)
        print("Valid Time:", t)
    except ValueError as e:
        print("Error:", e)
def test_time_invalid_minutes():
    try:
        t = Time(12, 60)
        print("Valid Time:", t)
    except ValueError as e:
        print("Error:", e)
if __name__ == "__main__":
    test_time_valid()
    test_time_invalid_hours()
    test_time_invalid_minutes()

# Test the student details function from Q11.py by entering random names and numbers by using random module and faker module
import random
from faker import Faker
fake = Faker()
def test_student_details():
    # Generate random student details
    name = fake.name()
    roll_number = str(random.randint(1, 100))
    marks = [random.randint(0, 100) for _ in range(3)]
    
    print(f"Testing with Name: {name}, Roll Number: {roll_number}, Marks: {marks}")
    
    # Simulate user input
    input_values = [name, roll_number, ' '.join(map(str, marks))]
    def mock_input(s):
        return input_values.pop(0)
    
    # Replace the built-in input function with our mock_input
    original_input = __builtins__.input
    __builtins__.input = mock_input
    
    try:
        read_student_details()
    finally:
        # Restore the original input function
        __builtins__.input = original_input
from Q11 import read_student_details
if __name__ == "__main__":
    test_student_details()
