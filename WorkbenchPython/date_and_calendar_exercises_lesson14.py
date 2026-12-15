#Exercise 85: Compute the Hypotenuse (23 Lines) Write a function that takes the lengths of the two shorter sides of a right triangle as its parameters. Return the hypotenuse of the triangle, computed using Pythagorean theorem, as the function’s result. Include a main program that reads the lengths of the shorter sides of a right triangle from the user, uses your function to compute the length of the hypotenuse, and displays the result.

# def hypotenuse(a, b):
#     return (a**2 + b**2) ** 0.5

# def main():
#     a = float(input("Enter the length of side a: "))
#     b = float(input("Enter the length of side b: "))

#     result = hypotenuse(a, b)
#     print(f"The length of the hypotenuse is {result:.2f}")

# main()


#Exercise 86: Taxi Fare (22 Lines) In a particular jurisdiction, taxi fares consist of a base fare of $4.00, plus $0.25 for every 140 meters travelled. Write a function that takes the distance travelled (in kilometers) as its only parameter and returns the total fare as its only result. Write a main program that demonstrates the function.


# base_fare = 4.00
# variable_rate = 0.25
# distance_per_rate = 140
# meters_per_km = 1000

# def taxi_fare(distance_km):
#     distance_meters = distance_km * meters_per_km
#     segment = distance_meters / distance_per_rate
#     total_fare = base_fare + variable_rate * segment
#     return total_fare

# def main():
#     distance = float(input("Enter the distance travelled (in kilometers): "))
#     result = taxi_fare(distance)
#     print(f"The total fare is ${result:.2f}")

# main()


#Exercise 91: Gregorian Date to Ordinal Date (72 Lines) An ordinal date consists of a year and a day within it, both of which are integers. The year can be any year in the Gregorian calendar while the day within the year ranges from one, which represents January 1, through to 365 (or 366 if the year is a leap year) which represents December 31. Ordinal dates are convenient when computing differences between dates that are a specific number of days (rather than months). For example, ordinal dates can be used to easily determine whether a customer is within a 90 day return period, the sell-by date for a food-product based on its production date, and the due date for a baby. Write a function named ordinalDate that takes three integers as parameters. These parameters will be a day, month and year respectively. The function should return the day within the year for that date as its only result. Create a main program that reads a day, month and year from the user and displays the day within the year for that date. Your main program should only run when your file has not been imported into another program.

# def is_leap_year(year):
#     return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)

# def ordinal_date(day, month, year):

#     days_in_month = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

#     if is_leap_year(year):
#         days_in_month[1] = 29
#     return sum(days_in_month[:month - 1]) + day

# def main():
#     day = int(input("Enter the day: "))
#     month = int(input("Enter the month: "))
#     year = int(input("Enter the year: "))

#     result = ordinal_date(day, month, year)
#     print(f"The day within the year is {result}")

# main()


#Exercise 92: Ordinal Date to Gregorian Date (103 Lines) Create a function that takes an ordinal date, consisting of a year and a day within in that year, as its parameters. The function will return the day and month corresponding to that ordinal date as its results. Ensure that your function handles leap years correctly. Use your function, as well as the ordinalDate function that you wrote previously, to create a program that reads a date from the user. Then your program should report a second date that occurs some number of days later. For example, your program could read the date a product was purchased and then report the last date that it can be returned (based on a return period that is a particular number of days), or your program could compute the due date for a baby based on a gestation period of 280 days. Ensure that your program correctly handles cases where the entered date and the computed date occur in different years.

# def is_leap_year(year):
#     return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)

# def ordinal_date(day, month, year):

#     days_in_month = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

#     if is_leap_year(year):
#         days_in_month[1] = 29
#     return sum(days_in_month[:month - 1]) + day

# def gregorian_date(ordinal_day, year):
#     days_in_month = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
#     if is_leap_year(year):
#         days_in_month[1] = 29

#     month = 1

#     for days in days_in_month:
#         if ordinal_day <= days:
#             break
#         ordinal_day -= days
#         month += 1
#     return month, ordinal_day

# def main():
#     day = int(input("Enter the day: "))
#     month = int(input("Enter the month: "))
#     year = int(input("Enter the year: "))
#     offset = int(input("Enter the offset: "))

#     start_ordinal_date = ordinal_date(day, month, year)
#     target_ordinal_date = start_ordinal_date + offset
#     target_year = year 

#     while True:
#         days_in_current_year = 366 if is_leap_year(target_year) else 365
#         if target_ordinal_date <= days_in_current_year:
#             break
#         target_ordinal_date -= days_in_current_year
#         target_year += 1

#     target_month, target_day = gregorian_date(target_ordinal_date, target_year)

#     print(f"The target date is {target_day}/{target_month}/{target_year}")

# main()


#Exercise 94: Is It a Valid Triangle? (33 Lines) If you have 3 straws, possibly of differing lengths, it may or may not be possible to lay them down so that they form a triangle when their ends are touching. For example, if all of the straws have a length of 6 inches then one can easily construct an equilateral triangle using them. However, if one straw is 6 inches long, while the other two are each only 2 inches long, then a triangle cannot be formed. More generally, if any one length is greater than or equal to the sum of the other two then the lengths cannot be used to form a triangle. Otherwise they can form a triangle. Write a function that determines whether or not three lengths can form a triangle. The function will take 3 parameters and return a Boolean result. If any of the lengths are less than or equal to 0 then your function should return False. Otherwise it should determine whether or not the lengths can be used to form a triangle using the method described in the previous paragraph, and return the appropriate result. In addition, write a program that reads 3 lengths from the user and demonstrates the behaviour of your function.

# def is_triangle(a, b, c):
#     if a <= 0 or b <= 0 or c <= 0:
#         return False
#     return a + b > c and a + c > b and b + c > a

# def main():
#     a = float(input("Enter the length of side a: "))
#     b = float(input("Enter the length of side b: "))
#     c = float(input("Enter the length of side c: "))

#     if is_triangle(a, b, c):
#         print("The triangle is valid")
#     else:
#         print("The triangle is invalid")

# main()


#Exercise 98: Is a Number Prime? (Solved, 28 Lines) A prime number is an integer greater than one that is only divisible by one and itself. Write a function that determines whether or not its parameter is prime, returning True if it is, and False otherwise. Write a main program that reads an integer from the user and displays a message indicating whether or not it is prime. Ensure that the main program will not run if the file containing your solution is imported into another program.

# def is_prime(n):

#     if n <= 1:
#         return False
#     for i in range(2, n):
#         if n % i == 0:
#             return False
#     return True

# def main():
#     n = int(input("Enter an integer: "))
#     if is_prime(n):
#         print("The number is prime")
#         return
#     print("The number is not prime")

# main()


#Exercise 99: Next Prime (27 Lines) In this exercise you will create a function named nextPrime that finds and returns the first prime number larger than some integer, n. The value of n will be passed to the function as its only parameter. Include a main program that reads an integer from the user and displays the first prime number larger than the entered value. Import and use your solution to Exercise 98 while completing this exercise.

# def is_prime(n):
#     if n <= 1:
#         return False
#     for i in range(2, int(n**0.5) + 1):
#         if n % i == 0:
#             return False
#     return True

# def next_prime(n):
#     candidate = n + 1
#     while not is_prime(candidate):
#         candidate += 1
#     return candidate

# def main():
#     n = int(input("Enter an integer: "))
#     result = next_prime(n)
#     print(f"The next prime number is {result}")


# main()



#Exercise 100: Random Password (Solved, 33 Lines) Write a function that generates a random password. The password should have a random length of between 7 and 10 characters. Each character should be randomly selected from positions 33 to 126 in the ASCII table. Your function will not take any parameters. It will return the randomly generated password as its only result. Display the randomly generated password in your file’s main program. Your main program should only run when your solution has not been imported into another file.

# import random
# import string

# min_ascii = 33
# max_ascii = 126
# min_length = 7
# max_length = 10

# def random_password():
#     length = random.randint(min_length, max_length)
#     password = ''
#     for i in range(length):
#         random.char = chr(random.randint(min_ascii, max_ascii))
#         password += random.char
#     return password

# def main():
#     print(f"Randomly generated password: {random_password()}")

# main()

#Exercise 101: Random License Plate (45 Lines) In a particular jurisdiction, older license plates consist of three letters followed by three digits. When all of the license plates following that pattern had been used, the format was changed to four digits followed by three letters. Write a function that generates a random license plate. Your function should have approximately equal odds of generating a sequence of characters for an old license plate or a new license plate. Write a main program that calls your function and displays the randomly generated license plate.

# import random
# import string


# def random_license_plate():
#         is_old_format = random.choice([True, False])
#         plate = ""
#         if is_old_format:
#             for _ in range(3):
#                  plate += random.choice(string.digits)
#             for _ in range(3):
#                  plate += random.choice(string.ascii_uppercase)

#         else:
#               for _ in range(4):
#                     plate += random.choice(string.digits)
#               for _ in range(3):
#                     plate += random.choice(string.ascii_uppercase)

#         return plate


# def main():
#       license_plate = random_license_plate()
#       print(f"Randomly generated license plate: {license_plate}")

# main()



