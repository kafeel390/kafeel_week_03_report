# ============================================================
#  PART A: SESSION EXERCISES (from the slides)
# ============================================================

# ------------------------------------------------------------
# Exercise 1: Predict the output
# ------------------------------------------------------------

# 1) f(4) returns 4 * 2 = 8
# Prediction: 8
def f(x):
    return x * 2

print(f(4))

# 2) g() prints "Hi" and has no return statement, so it returns None
# Prediction:
# Hi
# None
def g():
    print("Hi")

r = g()
print(r)

# 3) Default parameter b=10 is used -> 5 + 10 = 15
# Prediction: 15
def h(a, b=10):
    return a + b

print(h(5))

# 4) Rounds 7.456 to 1 decimal place -> 7.5
# Prediction: 7.5
print(round(7.456, 1))

# 5) math.sqrt(49) returns float 7.0
# Prediction: 7.0
import math

print(math.sqrt(49))

# 6) enumerate("ab") yields (0, 'a') and (1, 'b')
# Prediction:
# 0 a
# 1 b
for i, c in enumerate("ab"):
    print(i, c)


# ------------------------------------------------------------
# Exercise 2: Find and fix 4 bugs
# ------------------------------------------------------------

def average(nums):  # Bug 1 (SyntaxError): missing colon ':' at end of function header
    total = sum(nums)
    avg = total / len(nums)
    return avg  # Bug 2 (logic): missing return statement caused function to return None

result = average([72, 95])  # Bug 3 (TypeError): passed two arguments instead of a single list/iterable
print(f"Average: {result}")

import math  # Bug 4 (ModuleNotFoundError): module name is 'math', not 'maths'
print(math.sqrt(16))


# ------------------------------------------------------------
# Exercise 3: BMI calculator
# ------------------------------------------------------------

def calc_bmi(weight, height):
    """Calculate Body Mass Index from weight (kg) and height (m)."""
    return weight / (height ** 2)


def bmi_category(bmi):
    """Return the standard BMI weight category for a given BMI value."""
    if bmi < 18.5:
        return "Underweight"
    elif bmi < 25:
        return "Normal"
    elif bmi < 30:
        return "Overweight"
    else:
        return "Obese"


weight = float(input("Weight (kg): "))
height = float(input("Height (m): "))

bmi_value = calc_bmi(weight, height)
category = bmi_category(bmi_value)
print(f"BMI: {bmi_value:.2f} ({category})")


# ============================================================
#  PART B: TASKS
# ============================================================

# ------------------------------------------------------------
# Task 1: Three functions
# ------------------------------------------------------------

def circle_area(r):
    """Return the area of a circle with radius r."""
    return math.pi * (r ** 2)


def is_even(n):
    """Return True if integer n is even, otherwise False."""
    return n % 2 == 0


def c_to_f(c):
    """Convert temperature c from Celsius to Fahrenheit."""
    return c * 9 / 5 + 32


print(f"circle_area(3) -> {circle_area(3):.2f}")
print(f"is_even(7)     -> {is_even(7)}")
print(f"c_to_f(37)     -> {c_to_f(37)}")


# ------------------------------------------------------------
# Task 2: Predict the output
# ------------------------------------------------------------

# 1) Positional greeting "Salam" overrides default "Hello"
# Prediction: Salam, Sara!
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"

print(greet("Sara", "Salam"))

# 2) add() prints 5 and returns None, which is stored in x and printed
# Prediction:
# 5
# None
def add(a, b):
    print(a + b)

x = add(2, 3)
print(x)

# 3) Returning two values returns a tuple: (1, 9)
# Prediction: (1, 9)
def min_max(nums):
    return min(nums), max(nums)

print(min_max([4, 9, 1]))

# 4) divmod(17, 5) returns (quotient, remainder) -> (3, 2)
# Prediction: (3, 2)
print(divmod(17, 5))

# 5) Sorted by string length: "fig" (3), "kiwi" (4), "mango" (5)
# Prediction: ['fig', 'kiwi', 'mango']
print(sorted(["kiwi", "fig", "mango"], key=len))

# 6) ceil(4.1) rounds up to the next integer -> 5
# Prediction: 5
from math import ceil

print(ceil(4.1))


# ------------------------------------------------------------
# Task 3: Find and fix the bugs
# ------------------------------------------------------------

def get_total(nums):
    total = 0
    for n in nums:
        total += n
    return total  # Bug 1 (IndentationError): return was outside the function body

result = get_total([10, 20, 30])
print(result)  # Bug 2 (NameError): 'total' is local to get_total(); print 'result' instead

with open("total.txt", "w") as f:  # Bug 3 (io.UnsupportedOperation): opened in read mode "r" instead of write mode "w"
    f.write(str(result))  # Bug 4 (TypeError): f.write() requires a string, not an int


# ------------------------------------------------------------
# Task 4: Grade report from a CSV file
# ------------------------------------------------------------

import csv


def get_grade(marks):
    """Return a letter grade for numerical marks out of 100."""
    if marks >= 90:
        return "A"
    elif marks >= 80:
        return "B"
    elif marks >= 70:
        return "C"
    elif marks >= 50:
        return "D"
    else:
        return "F"


report_lines = []
total_marks = 0
student_count = 0

with open("marks.csv", mode="r", newline="", encoding="utf-8") as csv_file:
    reader = csv.DictReader(csv_file)
    for row in reader:
        student_name = row["name"].strip()
        student_score = int(row["marks"])
        grade = get_grade(student_score)
        line = f"{student_name}: {student_score} - {grade}"
        print(line)
        report_lines.append(line)
        total_marks += student_score
        student_count += 1

with open("report.txt", mode="w", encoding="utf-8") as report_file:
    for line in report_lines:
        report_file.write(line + "\n")

class_average = total_marks / student_count
print(f"Class average: {class_average:.2f}")

# Bonus check with pandas
try:
    import pandas as pd
    df = pd.read_csv("marks.csv")
    print(f"Pandas mean check: {df['marks'].mean():.2f}")
except ImportError:
    print("Install pandas to run the DataFrame mean check.")


# ------------------------------------------------------------
# Task 5: Your field
# ------------------------------------------------------------
# Option C (Public Policy / E-Governance):
# Calculate the on-time SLA compliance rate (%) for a public service
# portal: (on_time_requests / total_requests) * 100, rounded to 2 decimals.

def sla_compliance_rate(on_time_requests, total_requests):
    """Return the percentage of service requests resolved within SLA."""
    if total_requests <= 0:
        return 0.0
    rate = (on_time_requests / total_requests) * 100
    return round(rate, 2)


print("SLA compliance (450 / 500):", sla_compliance_rate(450, 500))
print("SLA compliance (188 / 200):", sla_compliance_rate(188, 200))