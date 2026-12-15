#Exercise 173: Total the Values (Solved, 29 Lines) Write a program that reads values from the user until a blank line is entered. Display the total of all of the values entered by the user (or 0.0 if the first value entered is a blank line). Complete this task using recursion. Your program may not use any loops. Hint: The body of your recursive function will need to read one value from the user, and then determine whether or not to make a recursive call. Your function does not need to take any arguments, but it will need to return a numeric result.

# def total(value):
#     if value == "":
#         return 0.0

#     else:
#         return float(value) + total(input("Enter a value: "))

# print(total(input("Enter a value: ")))


#Exercise 175: Recursive Decimal to Binary (34 Lines) In Exercise 82 you wrote a program that used a loop to convert a decimal number to its binary representation. In this exercise you will perform the same task using recursion. Write a recursive function that converts a non-negative decimal number to binary. Treat 0 and 1 as base cases which return a string containing the appropriate digit. For all other positive integers, n, you should compute the next digit using the remainder operator and then make a recursive call to compute the digits of n // 2. Finally, you should concatenate the result of the recursive call (which will be a string) and the next digit (which you will need to convert to a string) and return this string as the result of the function. Write a main program that uses your recursive function to convert a non-negative integer entered by the user from decimal to binary. Your program should display an appropriate error message if the user enters a negative value.

# def decimal_to_binary(n):
#     if n == 0:
#         return "0"

#     elif n == 1:
#         return "1"
#     else:
#         return str(n % 2) + decimal_to_binary(n // 2)

# print(decimal_to_binary(int(input("Enter a decimal number: "))))


#Exercise 176: The NATO Phonetic Alphabet (33 Lines) A spelling alphabet is a set of words, each of which stands for one of the 26 letters in the alphabet. While many letters are easily misheard over a low quality or noisy communication channel, the words used to represent the letters in a spelling alphabet are generally chosen so that each sounds distinct and is difficult to confuse with any other. The NATO phonetic alphabet is a widely used spelling alphabet. Each letter and its associated word is shown in Table 8.1. Write a program that reads a word from the user and then displays its phonetic spelling. For example, if the user enters Hello then the program should output Hotel Echo Lima Lima Oscar. Your program should use a recursive function to perform this task. Do not use a loop anywhere in your solution. Any non-letter characters entered by the user should be ignored. 134 8 Recursion Table 8.1 NATO phonetic alphabet Letter Word Letter Word Letter Word A Alpha J Juliet S Sierra B Bravo K Kilo T Tango C Charlie L Lima U Uniform D Delta M Mike V Victor E Echo N November W Whiskey F Foxtrot O Oscar X Xray G Golf P Papa Y Yankee H Hotel Q Quebec Z Zulu I India R Romeo

# NATO = {
#     "A": "Alpha",
#     "B": "Bravo",
#     "C": "Charlie",
#     "D": "Delta",
#     "E": "Echo",
#     "F": "Foxtrot",
#     "G": "Golf",
#     "H": "Hotel",
#     "I": "India",
#     "J": "Juliet",
#     "K": "Kilo",
#     "L": "Lima",
#     "M": "Mike",
#     "N": "November",
#     "O": "Oscar",
#     "P": "Papa",
#     "Q": "Quebec",
#     "R": "Romeo",
#     "S": "Sierra",
#     "T": "Tango",
#     "U": "Uniform",
#     "V": "Victor",
#     "W": "Whiskey",
#     "X": "Xray",
#     "Y": "Yankee",
#     "Z": "Zulu",
# }


# def phonetic_alphabet(word):
#     if word == "":
#         return ""


#     first_char = word[0].upper()
#     rest = word[1:]

#     if first_char in NATO:
#         remaining = phonetic_alphabet(rest)
#         if remaining != "":
#             return NATO[first_char] + " " + remaining
#         return NATO[first_char]
#     else:
#         return phonetic_alphabet(rest)

# user_input = input("Enter a word: ")
# print(phonetic_alphabet(user_input))
 

#Exercise 181: Possible Change (41 Lines) Create a program that determines whether or not it is possible to construct a particular total using a specific number of coins. For example, it is possible to have a total of $1.00 using four coins if they are all quarters. However, there is no way to have a total of $1.00 using 5 coins. Yet it is possible to have $1.00 using 6 coins by using 3 quarters, 2 dimes and a nickel. Similarly, a total of $1.25 can be formed using 5 coins or 8 coins, but a total of $1.25 cannot be formed using 4, 6 or 7 coins. Your program should read both the dollar amount and the number of coins from the user. Then it should display a clear message indicating whether or not the entered dollar amount can be formed using the number of coins indicated. Assume the existence of quarters, dimes, nickels and pennies when completing this problem. Your solution must use recursion. It cannot contain any loops.

# COINS = [25, 10, 5, 1]

# def possible_change(cents, num_coins, coin_index=0):

#     if cents == 0 and num_coins == 0:
#         return True
#     if cents <= 0 or num_coins <= 0 or coin_index >= len(COINS):
#         return False

#     current_coin = COINS[coin_index]

#     use_coin = possible_change(cents - current_coin, num_coins - 1, coin_index)

#     skip_coin = possible_change(cents, num_coins, coin_index + 1)

#     return use_coin or skip_coin

# def main():
#     dollar_amount = float(input("Enter a dollar amount: "))
#     num_coins = int(input("Enter the number of coins: "))

#     cents = round(dollar_amount * 100)

#     if possible_change(cents, num_coins):
#         print(f"It is possible to make a total of ${dollar_amount} using {num_coins} coins.")
#     else:
#         print(f"It is not possible to make a total of ${dollar_amount} using {num_coins} coins.")

# main()


#Exercise 186: Run-Length Encoding (Solved, 38 Lines) Write a recursive function that implements the run-length compression technique described in Exercise 185. Your function will take a list or a string as its only argument. It should return the run-length compressed list as its only result. Include a main program that reads a string from the user, compresses it, and displays the run-length encoded result. Hint: You may want to include a loop inside the body of your recursive function.

# def run_length_encoding(data):
#     if len(data) == 0:
#         return []

#     current_char = data[0]
#     count = 1

#     for i in range(1, len(data)):
#         if data[i] == current_char:
#             count += 1
#         else:
#             return [current_char, count] + run_length_encoding(data[i:])

#     return [current_char, count]

# def main():

#     user_input = input("Enter a string to compress: ")
#     compressed = run_length_encoding(user_input)
#     print("Compressed result:", compressed)

# main()


#END OF EXERCISES