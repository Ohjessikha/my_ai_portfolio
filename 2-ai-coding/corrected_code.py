
# Corrected Code
# Student Marks Calculator

def calculate_result(marks):
    if not marks:
        print("No marks provided")
        return

    total = sum(marks)
    average = total / len(marks)

    if average >= 40:
        result = "Pass"
    else:
        result = "Fail"

    print("Total Marks:", total)
    print("Average Marks:", average)
    print("Result:", result)


marks = [50, 40, 30, 40, 40]
calculate_result(marks)
