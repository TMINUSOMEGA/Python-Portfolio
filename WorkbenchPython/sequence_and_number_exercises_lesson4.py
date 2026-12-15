#------------------------------------------------------
#1. Number Albert Zaqaryan Lesson 11 Write a Python program to find the smallest number which are divisible by 12 and 15.

# biggest_number = int(input('Enter big number: '))
# smallest_number = int(input('Enter small number: '))
# if biggest_number < smallest_number:
#     smallest_number = biggest_number
# else:
#     biggest = smallest_number
# print(f'smallest number is {smallest_number}')


# a = int(input('Enter a: '))
# b = int(input('Enter b: '))
# for i in range(1, a * b + 1):
#     if i % a == 0 and i % b == 0:
#         print(i)
#         break


#------------------------------------------------------
#2. Odd or Even Albert Zaqaryan Lesson 11 Write a Python program to count the number of even and oddnumbers from a series of numbers(1-100).

# Number = input('Enter Number: ')
# even = 0
# odd = 0
# for i in Number:
#     if int(i) % 2 == 0:
#         even += 1
#     else:
#         odd += 1
# print(f'Even numbers -> {even}\n Odd numbers -> {odd}')

#------------------------------------------------------
#Fibonacci Albert Zaqaryan Lesson 11 Write a Python program to get the Fibonacci series between 0to 40:Fib_num = 0,1,1,2,3,5,8 …..

# Fibonacci = []
# for i in range(0, 40):
#     if i == 0 or i == 1:
#             Fibonacci.append(i)
#     else:
#         Fibonacci.append(Fibonacci[i - 1] + Fibonacci[i - 1])
# print("Fibonnacci numbers: ", Fibonacci)

#------------------------------------------------------
#4. Letters and numbers Albert Zaqaryan Lesson 11 Write a Python program that accepts a string and calculatethe number of digits and letters.string = ‘python 3.9’

# text = input('Enter text: ')
# digits = 0
# letters = 0
# for i in text:
#     if i.isdigit():
#         digits +=1
#     elif i.isalpha():
#         letters += 1
# print(f'Digits -> {digits}\nLetters -> {letters}')

#------------------------------------------------------
#5. Count Albert Zaqaryan Lesson 11 Write a Python program which have number (73421):You should calculate (7 + 3 + 4 ….):

# number = 73421
# summ = 0

# for digit in str(number):
#     summ += int(digit)
# print(summ)

#------------------------------------------------------
#Factorial

# number = int(input("Enter a number: "))
# def FACTORIAL(n):
#     result = 1 
#     for i in range(1, n+1):
#         result *= i
#     return result

# print(f"{number}! = {FACTORIAL(number)}")

#------------------------------------------------------
#Check

# age = float(input("Enter age: "))
# sex = input("Enter sex (MALE/FEMALE): ").strip().upper()
# if age >= 18 and age <= 20 and sex == "MALE":
#     print("Good.")
# else:
#     print("Not good.")

#------------------------------------------------------

#Exercise 1: Character and Digit Product Calculator

# text = input('Enter text: ')
# letters = 0
# product_of_digits = 1
# for i in text:
#     if i.isalpha():
#         letters += 1
#     elif i.isdigit():
#         product_of_digits *= int(i)
# print(f'Letters -> {letters}\nProduct of digits -> {product_of_digits}')


#------------------------------------------------------

#Exercise 2: Multiple Finder in a Range

# number = int(input('Enter number:'))
# for i in range(1, 31):
#     if i % number == 0 and i % 3 == 0:
#         print(f'{i} is multiple of {number}')
#     else:
#         print(f'{i} is not multiple of {number}')

#------------------------------------------------------
#Exercise 64: Discount Table

# customer = float(input("Enter order amout ($): "))
# discount_rates = 0.60

# Prices = {4.95, 9.95, 14.95, 19.95 ,24.95}

# if customer in Prices:  
#     discount = customer * discount_rates
#     final_amount = customer - discount

#     print(f"Order amount: {customer:.2f} $")
#     print(f"Discount: {discount:.2f} $")
#     print(f"Final amount: {final_amount:.2f} $")
# else:
#     print(f"Order amount: {customer:.2f} $")
#     print("Discount: 0 $")
#     print(f"Final amount: {customer:.2f} $")

#------------------------------------------------------
#Exercise 65: Temperature Conversion Table

# print("celsius | fahrenheit")

# for celsius in range(0, 101, 10):
#     fahrenheit = (celsius * 1.8) + 32
#     print(f"{celsius} | {fahrenheit}")

#------------------------------------------------------
#Exercise 70: Parity Bits

# Bits = (input("Enter [0.1]: "))
# ones_count = 0
# zeros_count = 0
# is_error = True

# for i in Bits :
#     if i == '1':
#         ones_count += 1
#     elif i == '0':
#         zeros_count += 1
#     else:
#         print(f"Error {i} is not a binary number.")
#         is_error = False
#         break
# print(f"Number of ones: {ones_count}")
# print(f"Number of zeros: {zeros_count}")

#------------------------------------------------------
#Exercise 71: Approximate π

# pi_approx = 3.0
# print(f'Approximation 1:{pi_approx}')
# k = 2
# denominator = k * (k + 1) * (k + 2)
# pi_approx += 3.0 / denominator
# for i in range(1, 15):
#     k += 2
#     denominator = k * (k + 1) * (k + 2)

# if i % 2 == 1:
#     pi_approx += 4.0 / denominator
# else:
#     pi_approx -= 4.0 / denominator
# print(f'Approximation 1: {i + 1}: {pi_approx}')

#------------------------------------------------------
#Exercise 72: Fizz-Buzz

# User = int(input("Enter a number: "))
# for i in range(1, User + 1):
#     if i % 3 == 0 and i % 5 == 0:
#         print("Fizz-Buzz")
#     elif i % 3 == 0:
#         print("Fizz")
#     elif i % 5 == 0:
#         print("Buzz")
#     else:
#         print(i)

#END #END #END #END #END #END #END #END #END #END #END #END