#Exercise 110: Sorted Order (Solved, 22 Lines)Write a program that reads integers from the user and stores them in a list. Yourprogram should continue reading values until the user enters 0. Then it should displayall of the values ntered by the user (except for the 0) in ascending order, with onevalue appearing on each line. Use either the sort method or the sorted functionto sort the list.

# number = []

# while True:
#     value = int(input("Enter a number: "))
#     if value == 0:
#         break
#     number.append(value)
# sorted_numbers = sorted(number)
# for n in sorted_numbers:
#     print(n)


#Exercise 111: Reverse Order(20 Lines)Write a program that reads integers from the user and stores them in a list. Use 0 asa sentinel value to mark the end of the input. Once all of the values have been readyourprogam sould display them (except for the 0) in reverse order, with one valueappearing on each line.

# number = []

# while True:
#     value = int(input("Enter a number: "))
#     if value == 0:
#         break
#     number.append(value)
# reserve_numbers = number[::-1]
# for n in reserve_numbers:
#     print(n)


#Exercise 112: Remove Outliers (Solved, 44 Lines) When analysing data collected as part of a science experiment it may be desirable to remove the most extreme values before performing other calculations. Write a function that takes a list of values and an non-negative integer, n, as its parameters. The function should create a new copy of the list with the n largest elements and the n smallest elements removed. Then it should return the new copy of the list as the function’s only result. The order of the elements in the returned list does not have to match the order of the elements in the original list. Write a main program that demonstrates your function. It should read a list of numbers from the user and remove the two largest and two smallest values from it by calling the function described previously. Display the list with the outliers removed, followed by the original list. Your program should generate an appropriate error message if the user enters less than 4 values.
# number = []
# def remove_outliers(values, n):
#     sorted_values = sorted(values)
#     new_values = sorted_values[n:-n]
#     return new_values
# while True:
#     value = int(input("Enter a number: "))
#     if value == 0:
#         break
#     number.append(value)
# if len(number) < 4:
#     print("Error: you must enter at least 4 values.")
# else:
#     trimmed = remove_outliers(number, 2)
#     print(trimmed)
#     print(number)


#Exercise 113: Avoiding Duplicates (Solved, 21 Lines) In this exercise, you will create a program that reads words from the user until the user enters a blank line. After the user enters a blank line your program should display each word entered by the user exactly once. The words should be displayed in the same order that they were first entered. For example, if the user enters: first second first third second then your program should display: first second third

# word_list = []
# while True:
#     word = input("Enter a word: ")
#     if word == "":
#         break
#     if word in word_list:
#         continue
#     word_list.append(word)
# for word in word_list:
#     print(word)

#Exercise 115: List of Proper Divisors (36 Lines) A proper divisor of a positive integer, n, is a positive integer less than n which divides evenly into n. Write a function that computes all of the proper divisors of a positive integer. The integer will be passed to the function as its only parameter. The function will return a list containing all of the proper divisors as its only result. Complete this exercise by writing a main program that demonstrates the function by reading a value from the user and displaying the list of its proper divisors. Ensure that your main program only runs when your solution has not been imported into another file.

# def proper_divisors(n):
#     divisors = []
#     for i in range(1, n):
#         if n % i == 0:
#             divisors.append(i)
#     return divisors

# while True:
#     value = int(input("Enter a number: "))
#     if value == 0:
#         break
#     divisors = proper_divisors(value)
#     print(divisors)

#Exercise 116: Perfect Numbers (Solved, 35 Lines) An integer, n, is said to be perfect when the sum of all of the proper divisors of n is equal to n. For example, 28 is a perfect number because its proper divisors are 1, 2, 4, 7 and 14, and 1 + 2 + 4 + 7 + 14 = 28. Write a function that determines whether or not a positive integer is perfect. Your function will take one parameter. If that parameter is a perfect number then your function will return True. Otherwise it will return False. In addition, write a main program that uses your function to identify and display all of the perfect numbers between 1 and 10,000. Import your solution to Exercise 115 when completing this task.

# def proper_divisors(n):
#     divisors = []
#     for i in range(1, n):
#         if n % i == 0:
#             divisors.append(i)
#     return divisors

# def is_perfect(n):
#     divisors = proper_divisors(n)
#     sum_of_divisors = 0
#     for i in divisors:
#         sum_of_divisors += i
#     return sum_of_divisors == n

# for i in range(1, 10001):
#     if is_perfect(i):
#          print(i, "is a perfect number.")
        

#Exercise 117: Only the Words (38 Lines) In this exercise you will create a program that identifies all of the words in a string entered by the user. Begin by writing a function that takes a string as its only parameter. Your function should return a list of the words in the string with the punctuation marks at the edges of the words removed. The punctuation marks that you must consider include commas, periods, question marks, hyphens, apostrophes, exclamation points, colons, and semicolons. Do not remove punctuation marks that appear in the middle of a word, such as the apostrophes used to form a contraction. For example, if your function is provided with the string "Contractions include: don’t, isn’t, and wouldn’t." then your function should return the list ["Contractions", "include", "don’t", "isn’t", "and", "wouldn’t"]

# def remove_punctuation(string):
#     punctuation = ",.!?:;'-"
#     words = string.split()
#     new_words = []
#     for word in words:
#         stripped_word = word.strip(punctuation)
#         new_words.append(stripped_word)
#     return new_words

# while True:
#     string = input("Enter a string: ")
#     if string == "":
#         break
#     words = remove_punctuation(string)
#     for word in words:
#         print(word)
    

#Exercise 121: Random Lottery Numbers (Solved, 28 Lines) In order to win the top prize in a particular lottery, one must match all 6 numbers on his or her ticket to the 6 numbers between 1 and 49 that are drawn by the lottery organizer. Write a program that generates a random selection of 6 numbers for a lottery ticket. Ensure that the 6 numbers selected do not contain any duplicates. Display the numbers in ascending order.

# import random
# numbers = []
# while len(numbers) < 6:
#     number = random.randint(1, 49)
#     if number not in numbers:
#         numbers.append(number)
# numbers.sort()
# print(numbers)


#END OF EXERCISES