birth_year = int(input("Enter your birth year: "))
if birth_year <0:
    print("Invalid input. Please enter a valid year.")
user_age = 2026 - birth_year
print("Your age is:", user_age)