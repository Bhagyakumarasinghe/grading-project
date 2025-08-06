
def get_marks():
    try:
        marks = int(input("Enter your marks (0-100): "))
        if 0 <= marks <= 100:
            return marks
        else:
            print("Error: Marks should be between 0 and 100.")
            return None
    except ValueError:
        print("Error: Please enter a valid number.")
        return None

def get_grade(marks):
    if 75 <= marks <= 100:
        return "A"
    elif 65 <= marks <= 74:
        return "B"
    elif 55 <= marks <= 64:
        return "C"
    elif 35 <= marks <= 54:
        return "S"
    else:
        return "F"

# Main program
marks = get_marks()
if marks is not None:
    grade = get_grade(marks)
    print("Your grade is:", grade)
