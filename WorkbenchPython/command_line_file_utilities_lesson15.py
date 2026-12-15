#Exercise 149: Display the Head of a File (Solved, 40 Lines) Unix-based operating systems usually include a tool named head. It displays the first 10 lines of a file whose name is provided as a command line argument. Write a Python program that provides the same behaviour. Display an appropriate error message if the file requested by the user does not exist, or if the command line argument is omitted.

# import sys

# if len(sys.argv) < 2:
#     print("Please provide a file name")
#     sys.exit()

# try:
#     with open(sys.argv[1]) as f:
#         lines = f.readlines()[:10]
#         for line in lines:
#              print(line, end="")
# except FileNotFoundError:
#     print(f"File {sys.argv[1]} not found")
    

#Exercise 150: Display the Tail of a File (Solved, 35 Lines) Unix-based operating systems also typically include a tool named tail. It displays the last 10 lines of a file whose name is provided as a command line argument. Write a Python program that provides the same behaviour. Display an appropriate error message if the file requested by the user does not exist, or if the command line argument is omitted. There are several different approaches that can be taken to solve this problem. One option is to load the entire contents of the file into a list and then display its last 10 elements. Another option is to read the contents of the file twice, once to count the lines, and a second time to display its last 10 lines. However, both of these solutions are undesirable when working with large files. Another solution exists that only requires you to read the file once, and only requires you to store 10 lines from the file at one time. For an added challenge, develop such a solution.

# import sys

# buffer = []


# if len(sys.argv) < 2:
#     print("Please provide a file name")
#     sys.exit()

# try:
#     with open(sys.argv[1]) as f:
#         for line in f:
#             buffer.append(line)
#             if len(buffer) > 10:
#                 buffer.pop(0)
#         for line in buffer:
#             print(line, end="")

# except FileNotFoundError:
#     print(f"File {sys.argv[1]} not found")


#Exercise 151: Concatenate Multiple Files (Solved, 28 Lines) Unix-based operating systems typically include a tool named cat, which is short for concatenate. Its purpose is to display the concatenation of one or more files whose names are provided as command line arguments. The files are displayed in the same order that they appear on the command line. Create a Python program that performs this task. It should generate an appropriate error message for any file that cannot be displayed, and then proceed to the next file. Display an appropriate error message if your program is started without any command line arguments.

# import sys

# if len(sys.argv) < 2:
#     print("Please provide a file name")
#     sys.exit()

# for file in sys.argv[1:]:
#     try:
#         with open(file) as f:
#             for line in f:
#                 print(line, end="")
#     except FileNotFoundError:
#         print(f"File {file} not found")

#Exercise 152: Number the Lines in a File (23 Lines) Create a program that reads lines from a file, adds line numbers to them, and then stores the numbered lines into a new file. The name of the input file will be read from the user, as will the name of the new file that your program will create. Each line in the output file should begin with the line number, followed by a colon and a space, followed by the line from the input file.

# import sys

# input_file = input("Enter the name of the input file: ")
# output_file = input("Enter the name of the output file: ")

# try: 
#     with open(input_file) as f:
#         with open(output_file, "w") as g:
#             for i, line in enumerate(f, 1):
#                 g.write(f"{i}: {line}")
#                 print(f"{i}: {line}", end="")
# except FileNotFoundError:
#     print(f"File {input_file} not found")


#Exercise 153: Find the Longest Word in a File (39 Lines) In this exercise you will create a Python program that identifies the longest word(s) in a file. Your program should output an appropriate message that includes the length of the longest word, along with all of the words of that length that occurred in the file. Treat any group of non-white space characters as a word, even if it includes digits or punctuation marks.

# import sys

# if len(sys.argv) > 1:
#     file_name = sys.argv[1]
# else:
#     file_name = input("Enter the name of the file: ")

# try:
#     with open(file_name, 'r') as f:
#         max_length = 0
#         longest_words = []

#         for line in f:
#             words = line.split()
#             for word in words:
                
#                 if len(word) > max_length:
#                     max_length = len(word)
#                     longest_words = [word]
#                 elif len(word) == max_length and word not in longest_words:
#                     longest_words.append(word)
#     if max_length > 0:
#         print(f"The longest word in {file_name} is {max_length} characters long.")
#         print(f"The words of that length are: {', '.join(longest_words)}")
#     else:
#         print(f"The file {file_name} does not contain any words.")
# except FileNotFoundError:
#     print(f"File {file_name} not found")
    

#Exercise 156: Sum a Collection of Numbers (Solved, 26 Lines) Create a program that sums all of the numbers entered by the user while ignoring any input that is not a valid number. Your program should display the current sum after each number is entered. It should display an appropriate message after each non-numeric input, and then continue to sum any additional numbers entered by the user. Exit the program when the user enters a blank line. Ensure that your program works correctly for both integers and floating-point numbers. Hint: This exercise requires you to use exceptions without using files.

# sum = 0.0

# while True:
#     user_input = input("Enter a number: ")

#     if user_input == "":
#         break
#     try:
#         number = float(user_input)
#         sum += number
#         print(f"The sum is {sum}")
#     except ValueError:
#         print("Invalid input. Please enter a valid number.")

# print(f"The sum of all numbers entered is {sum}")

#Exercise 159: Two Word Random Password (Solved, 39 Lines) While generating a password by selecting random characters usually creates one that is relatively secure, it also generally gives a password that is difficult to memorize. As an alternative, some systems construct a password by taking two English words and concatenating them. While this password may not be as secure, it is normally much easier to memorize. Write a program that reads a file containing a list of words, randomly selects two of them, and concatenates them to produce a new password. When producing the password ensure that the total length is between 8 and 10 characters, and that each word used is at least three letters long. Capitalize each word in the password so that the user can easily see where one word ends and the next one begins. Finally, your program should display the password for the user.

# import random
# import sys

# word_list = []
# filename = sys.argv[1] if len(sys.argv) > 1 else "words.txt"

# try:
#     with open(filename, 'r') as f:
#         for line in f:
#             word = line.strip()
#             if len(word) >= 3:
#                 word_list.append(word)
# except FileNotFoundError:
#     print("File not found")
#     sys.exit(1)

# if not word_list:
#     print("No words found")
#     sys.exit(1)

# def generate_password(word_list):
#     for _ in range(1000):
#         word1 = random.choice(word_list)
#         word2 = random.choice(word_list)
#         total_length = len(word1) + len(word2)

#         if 8 <= total_length <= 10:
#             return word1.capitalize() + word2.capitalize()
#     return None

# password = generate_password(word_list)

# if password:
#     print(password)
# else:
#     print("Password not generated")

