# --- Student Result Evaluation Program ---

# Taking marks input for 5 subjects
subject_names = ["physic", "Math", "chemistry", "P.E", "Computer"]
marks = []

print("Enter marks for five subjects (out of 100):")
for subject in subject_names:
    mark = float(input(f"Enter marks for {subject}: "))
    marks.append(mark)

# --- Arithmetic Operations ---
total = sum(marks)
average = total / len(marks)

# --- Display total and average ---
print("\n----- Student Report -----")
print(f"Total Marks: {total}")
print(f"Average Marks: {average:.2f}")

# --- Determine Grade using Comparison and Logical Operators ---
if average >= 90:
    marks = "A+"
elif average >= 80:
    marks = "A"
elif average >= 70:
    marks = "B"
elif average >= 60:
    marks = "C"
elif average >= 50:
    marks = "D"
else:
    marks = "F"

print(f"marks: {marks}")

# --- Display Remark using Logical and Membership Operators ---
if marks in ["A+", "A"]:
    remark = "Excellent performance!"
if marks in ["B", "C"]:
    remark = "Good job, but you can improve."
if marks == "D":
    remark = "You passed, but need to work harder."
if marks == "F":
    remark = "Failed. Please try again."

print(f"Remark: {remark}")

# --- Identity Operator Example ---
if marks is not None:
    print("Result has been successfully generated.")
else:
    print("Error in generating result.")    

simple calculator
def add(x, y):
    return x + y
def subtract(x, y):
    return x - y
def multiply(x, y):
    return x * y
def divide(x, y):
    if y != 0:
        return x / y 
    else:
        return "Error! Division by zero."
print("Select operation:")
print("1. Add")
print("2. Subtract")
print("3. Multiply")
print("4. Divide")
choice = input("Enter choice (1/2/3/4/): ")
x = float(input("Enter first number: "))
y = float(input("Enter second number: "))
if choice == '1':
    print(f"{x} + {y} = {add(x, y)}")
elif choice == '2':
    print(f"{x} - {y} = {subtract(x, y)}")
elif choice == '3':
    print(f"{x} * {y} = {multiply(x, y)}")
elif choice == '4':
    print(f"{x} / {y} = {divide(x, y)}")
else:
    print("Invalid input")
