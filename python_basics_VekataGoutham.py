# Task 1: Variables and Data Types

name = str(input("Enter your Name: "))
age = int(input("Enter your Age: "))
height = float(input("Enter your Height in meters : "))
is_student = bool(input("Are you student? (True or False): "))

print(name, age, height, is_student)

# Task 2: String Formatting
print(f"Name: {name} | Age: {age} | Height: {height} | Student: {is_student}")

# Task 3: Arithmetic Operations Using the age variable, calculate and print:
age_months = age*12
age_days = age*365
age_divided = age/7
age_raised_power = age**2

print(f"Age in months: {age_months}\nAge in days (assume 365 days/year): {age_days}\nThe remainder when age is divided by 7 {age_divided}\nAge raised to the power of 2: {age_raised_power}")