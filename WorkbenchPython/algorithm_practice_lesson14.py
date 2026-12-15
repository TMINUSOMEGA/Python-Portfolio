#4. 2 input ( , ): Using the function name "age," check the data in the list where people's ages and names are stored.

# def age(name_input, age_input):

#     people = [
#             {"name": "Obama", "age": "24"},
#             {"name": "Hillary", "age": "27"},
#             {"name": "Epstein", "age": "25"},
#             {"name": "Trump", "age": "47"},
#             {"name": "AsmonBald", "age": "34"}
#         ]

#     for person in people:
#         if person["age"] == age_input:
#             return f"Found by age: {person['name']} is {person['age']}"
#         if person['name'].lower() == name_input.lower():
#             return f"Found by name: {person['name']} is {person['age']}"

#     return 'Not Found'


# user_name = input("Enter your name: ")
# user_age = input("Enter your age: ")

# result = age(user_name, user_age)
# print(result)

#5. Find the roots of the quadratic equation 6x² + 10x – 1 = 0.
# import math
# def quadratic(a, b, c):
#     root1 = (-b + math.sqrt(b**2 - 4*a*c))/(2*a)
#     root2 = (-b - math.sqrt(b**2 - 4*a*c))/(2*a)
#     return root1, root2
# print(quadratic(6, 10, -1))

#6.3. Given the sides of a triangle, calculate the area of ​​the triangle using Heron's formula.
# import math

# def traingle_area(a, b, c):
#     s = (a + b + c) / 2
#     area = math.sqrt(s * (s - a) * (s - b) * (s - c))
#     return area

# print(traingle_area(3, 4, 5))


#Rock Paper Scissors
# import random

# scores = 0
# round_num = 0
# game_over = False

# choices = {1: "rock", 2: "paper", 3: "scissors"}

# while not game_over:
#     round_num += 1
#     print(f"\n---- Round {round_num} ----")

#     computer = random.randint(1, 3)
#     player = int(input("Enter (1) Rock, (2) Paper, or (3) Scissors: "))

#     if player not in choices:
#         print("Invalid choice. Please enter a number between 1 and 3.")
#         continue
#     print(f"You chose: {choices[player]}")
#     print(f"Computer chose: {choices[computer]}")

#     if player == computer:
#         print("It's a tie!")
#     elif (player == 1 and computer == 3) or \
#          (player == 2 and computer == 1) or \
#          (player == 3 and computer == 2):
#         print("You win!")
#         scores += 1
#     else:
#         print("You lose!")
#         game_over = True

# print(f"Final score: {scores}")


#15. dict- {'D': 56, 'E': 12, 'F': 69, 'C': 45, 'B': 23, 'A': 67} 3 Given the following: Print only the (key, value) pairs with the largest values.

# dict = {'D': 56, 'E': 12, 'F': 69, 'C': 45, 'B': 23, 'A': 67}

# max_value = max(dict.values())
# print(max_value)

#24. , a = [1, 2, 3, 4, 5] Write a function that calculates the product of all elements in the array.

# a = [1, 2, 3, 4, 5]

# def product(array):
#     result = 1
#     for number in array:
#         result *= number
#     return result
# print(product(a))


#25. Find the factorial of an arbitrary number using recursion.

# def factorial(n):
#     if n == 0:
#         return 1 
#     else:
#         return n * factorial(n-1)

# print(factorial(5))

 # base case