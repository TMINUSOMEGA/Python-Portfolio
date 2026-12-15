#Task 1. Test assignment


# for row in range(6):
#     for col in range(6):
#         value = row + 2 * col
#         print(f"{value}", end="\t")
#     print()

#------------------------------------------------------
#Task 5. Prime Numbers

# total_number = int(input("Enter the number of numbers: "))
# prime_count = 0
# is_prime = True

# for _ in range(total_number):
#     num = int(input("Enter a number: "))
#     is_prime = True
#     if num < 2:
#         is_prime = False
#     else: 
#         for i in range(2, num):
#             if num % i == 0:
#                 is_prime = False
#                 break
#     if is_prime:
#         prime_count += 1
# print(f"Number of prime numbers in the sequence: {prime_count}")

#------------------------------------------------------
#Task 6. Sum of factorials
# n = int(input("Enter a number: "))
# sum_of_factorials = 0

# for i in range(1, n + 1):
#     factorial = 1

#     for j in range(1, i + 1):
#         factorial *= j

#     sum_of_factorials += factorial
# print(f"Sum of factorials is: {sum_of_factorials}")
#------------------------------------------------------
# Task 7. The greatest sum of digits

# total_count = int(input("Enter the number of numbers: "))

# max_sum = 0
# max_number = 0

# for _ in range(total_count):
#     number = int(input("Enter a number: "))

#     sum_of_digits = 0
#     for digit in str(number):
#         sum_of_digits += int(digit)

#     if sum_of_digits > max_sum:
#         max_sum = sum_of_digits
#         max_number = number
# print(f"Number with the largest sum of digits: {max_number}")
# print(f"The greatest sum of digits is: {max_sum}")

#------------------------------------------------------
#Task 10. The Pit

# n = int(input("Enter a number: "))

# for i in range(1, n + 1):
#     left_part = ""
#     for num in range(n, n - i, -1):
#         left_part += str(num)

#     dots_part = "." * (2 * (n - i))

#     right_part = ""
#     for num in range(n - i + 1, n + 1):
#         right_part += str(num)
#     print(f"{left_part}{dots_part}{right_part}")
#--------------------------------------------------------