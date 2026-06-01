# Convert Celsius to Fahrenheit


print("""
========== PYTHON ASSIGNMENT MENU ==========

1  - Celsius to Fahrenheit
2  - Area of a Rectangle
3  - Calculate Compound Interest
4  - Perimeter of a Rectangle
5  - Average of Three Numbers
6  - Square and Cube of a Number
7  - Distribute Items Equally
8  - Calculate Profit or Loss
9  - Total Marks and Percentage
10 - Salary Calculator
11 - Age in Months and Days
12 - Currency Converter (USD to PKR)
13 - Sum of First N Natural Numbers
14 - Percentage of Correct Answers
15 - Speed, Distance, and Time
16 - Calculate Body Mass Index (BMI)
17 - Convert Minutes to Hours and Minutes

===========================================
""")
# press the question number you want the solution to
number = int(input("Enter Question Number (1-17): "))


if (number == 1):
    celsius = float(input("Enter temperature in Celsius: "))

    fahrenheit = (celsius * 9/5) + 32

    print("Temperature in Fahrenheit:", fahrenheit)


elif (number == 2):
    # Calculate Area of a Rectangle

    length = float(input("Enter length: "))
    width = float(input("Enter width: "))
    area = length * width
    print("Area of the rectangle:", area)


elif (number == 3):
    # Calculate Compound Interest

    P = float(input("Enter Principal Amount (P): "))
    R = float(input("Enter Annual Interest Rate (R): "))
    T = float(input("Enter Time in Years (T): "))

    CI = P * (1 + R / 100) ** T - P
    print("Compound Interest:", CI)


elif (number == 4):
    # Calculate Perimeter of a Rectangle

    length = float(input("Enter length: "))
    width = float(input("Enter width: "))

    perimeter = 2 * (length + width)

    print("Perimeter of the rectangle:", perimeter)

# Question 5: Average of Three Numbers
if number == 5:
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    c = float(input("Enter third number: "))

    average = (a + b + c) / 3
    print("Average =", average)

# Question 6: Square and Cube of a Number
elif number == 6:
    num = float(input("Enter a number: "))

    print("Square =", num ** 2)
    print("Cube =", num ** 3)

# Question 7: Distribute Items Equally
elif number == 7:
    n = int(input("Enter total candies: "))
    k = int(input("Enter total students: "))

    each = n // k
    left = n % k

    print("Candies each student gets =", each)
    print("Candies left =", left)

# Question 8: Calculate Profit or Loss
elif number == 8:
    cost_price = float(input("Enter cost price: "))
    selling_price = float(input("Enter selling price: "))

    if selling_price > cost_price:
        print("Profit =", selling_price - cost_price)
    elif cost_price > selling_price:
        print("Loss =", cost_price - selling_price)
    else:
        print("No Profit No Loss")

# Question 9: Total Marks and Percentage
elif number == 9:
    m1 = float(input("Enter marks of subject 1: "))
    m2 = float(input("Enter marks of subject 2: "))
    m3 = float(input("Enter marks of subject 3: "))
    m4 = float(input("Enter marks of subject 4: "))
    m5 = float(input("Enter marks of subject 5: "))

    total = m1 + m2 + m3 + m4 + m5
    percentage = (total / 500) * 100
    average = total / 5

    print("Total Marks =", total)
    print("Percentage =", percentage)
    print("Average =", average)

# Question 10: Salary Calculator
elif number == 10:
    basic = float(input("Enter basic salary: "))

    hra = basic * 0.20
    da = basic * 0.15
    total_salary = basic + hra + da

    print("HRA =", hra)
    print("DA =", da)
    print("Total Salary =", total_salary)

# Question 11: Age in Months and Days
elif number == 11:
    age = int(input("Enter age in years: "))

    months = age * 12
    days = age * 365

    print("Age in Months =", months)
    print("Age in Days =", days)

# Question 12: Currency Converter
elif number == 12:
    usd = float(input("Enter amount in USD: "))

    exchange_rate = 280
    pkr = usd * exchange_rate

    print("Amount in PKR =", pkr)

# Question 13: Sum of First N Natural Numbers
elif number == 13:
    n = int(input("Enter value of n: "))

    total = n * (n + 1) / 2

    print("Sum =", total)

# Question 14: Percentage of Correct Answers
elif number == 14:
    total_questions = int(input("Enter total questions: "))
    correct_answers = int(input("Enter correct answers: "))

    percentage = (correct_answers / total_questions) * 100

    print("Percentage Score =", percentage)

# Question 15: Speed, Distance and Time
elif number == 15:
    distance = float(input("Enter distance: "))
    time = float(input("Enter time: "))

    speed = distance / time

    print("Speed =", speed)

# Question 16: Calculate BMI
elif number == 16:
    weight = float(input("Enter weight (kg): "))
    height = float(input("Enter height (m): "))

    bmi = weight / (height ** 2)

    print("BMI =", bmi)

# Question 17: Convert Minutes to Hours and Minutes
elif number == 17:
    minutes = int(input("Enter minutes: "))

    hours = minutes // 60
    remaining_minutes = minutes % 60

    print(hours, "hours", remaining_minutes, "minutes")

else:
    print("Invalid question number!")
