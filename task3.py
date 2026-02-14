# grade_calculator.py (Refactored Version)

marks_input = input("Enter your marks (0 - 100): ")
if not marks_input.isdigit():
    print("Invalid input! Please enter numbers only.")
else:
    marks = int(marks_input)
    if marks < 0 or marks > 100:
        print("Invalid marks! Marks must be between 0 and 100.")
    else:
        # Assign grade
        if marks >= 90:
            grade = "A"
        elif marks >= 75:
            grade = "B"
        elif marks >= 50:
            grade = "C"
        elif marks >= 35:
            grade = "D"
        else:
            grade = "F"
        print("Your Grade is:", grade)
        
        if grade == "A" or grade == "B":
            print("Congratulations! You qualify for scholarship.")
        elif grade == "F":
            print("You need to reappear for the exam.")
        else:
            print("Keep working hard!")
