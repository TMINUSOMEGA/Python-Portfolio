#Exercise 151: Concatenate Multiple Files (Solved, 28 Lines) Unix-based operating systems typically include a tool named cat, which is short for concatenate. Its purpose is to display the concatenation of one or more files whose names are provided as command line arguments. The files are displayed in the same order that they appear on the command line. Create a Python program that performs this task. It should generate an appropriate error message for any file that cannot be displayed, and then proceed to the next file. Display an appropriate error message if your program is started without any command line arguments. File name info.txt .

# import sys

# if len(sys.argv) < 2:
#     print("Error: Please provide at least one file name.", file=sys.stderr)
#     sys.exit(1)


# for file_name in sys.argv[1:]:
#     try:
#         with open(file_name, "r") as f:
#             print(f.read(), end="")
#     except FileNotFoundError:
#         print(f"Error: File '{file_name}' not found.", file=sys.stderr)
#     except PermissionError:
#         print(f"Error: Permission denied for file '{file_name}'.", file=sys.stderr)   
#     except Exception as e:
#         print(f"Error reading '{file_name}': {e}", file=sys.stderr) 



#Exercise 152: Number the Lines in a File (23 Lines) Create a program that reads lines from a file, adds line numbers to them, and then stores the numbered lines into a new file. The name of the input file will be read from the user, as will the name of the new file that your program will create. Each line in the output file should begin with the line number, followed by a colon and a space, followed by the line from the input file.

# import sys
# import os

# input_file_name = input("Enter the name of the input file: ")
# output_file_name = input("Enter the name of the output file: ")

# try:
#     with open(input_file_name, "r") as inf, open(output_file_name, "w") as outf:

#         for i, line in enumerate(inf, start=1):
#             outf.write(f"{i}:{line}")

# except FileNotFoundError:
#     print(f"Error: File '{input_file_name}' not found.", file=sys.stderr)
# except PermissionError:
#     print(f"Error: Permission denied for file '{input_file_name}'.", file=sys.stderr)
# except Exception as e:
#     print(f"Error reading '{input_file_name}': {e}", file=sys.stderr)
# else:
#     print(f"Lines numbered and written to '{output_file_name}'.")


#Exercise 154: Letter Frequencies (43 Lines) One technique that can be used to help break some simple forms of encryption is frequency analysis. This analysis examines the encrypted text to determine which characters are most common. Then it tries to map the most common letters in English, such as E and T, to the most commonly occurring characters in the encrypted text. Write a program that initiates this process by determining and displaying the frequencies of all of the letters in a file. Ignore spaces, punctuation marks, and digits as you perform this analysis. Your program should be case insensitive, treating a and A as equivalent. The user will provide the name of the file to analyze as a command line argument. Your program should display a meaningful error message if the user provides the wrong number of command line arguments, or if the program is unable to open the file indicated by the user.

# import sys
# import collections
# from collections import Counter

# def main():
#     if len(sys.argv) != 2:
#         print("Error: Please provide at least one file name.", file=sys.stderr)
#         sys.exit(1)

#     file_name = sys.argv[1]
#     try:
#         with open(file_name, "r") as f:
#             content = f.read()

#             letter_frequencies = [char.upper() for char in content if char.isalpha()]

#             letter_frequencies = Counter(letter_frequencies)

#     except FileNotFoundError:
#         print(f"Error: File '{file_name}' not found.", file=sys.stderr)
#     except PermissionError:
#         print(f"Error: Permission denied for file '{file_name}'.", file=sys.stderr)
#     except Exception as e:
#         print(f"Error reading '{file_name}': {e}", file=sys.stderr)
#     else:
#         print(f"Letter frequencies for '{file_name}':")
#         for letter, count in letter_frequencies.most_common():
#             print(f"{letter}: {count}")

# if __name__ == "__main__":
#     main()


#Exercise 155:Words that Occur Most (37 Lines) Write a program that displays the word (or words) that occur most frequently in a file. Your program should begin by reading the name of the file from the user. Then it should process every line in the file. Each line will need to be split into words, and any leading or trailing punctuation marks will need to be removed from each word. Your program should also ignore capitalization when counting how many times each word occurs. Hint: You will probably find your solution to Exercise 117 helpful when completing this task.

# import sys
# from collections import Counter

# def main():
#     if len(sys.argv) != 2:
#         print("Error: Please provide at least one file name.", file=sys.stderr)
#         sys.exit(1)

#     file_name = sys.argv[1]
#     try:
#         with open(file_name, "r") as f:
#             content = f.read()

#             words = [word.strip().lower() for word in content.split() if word.strip()]
#             word_counts = Counter(words)

#     except FileNotFoundError:
#         print(f"Error: File '{file_name}' not found.", file=sys.stderr)
#     except PermissionError:
#         print(f"Error: Permission denied for file '{file_name}'.", file=sys.stderr)
#     except Exception as e:
#         print(f"Error reading '{file_name}': {e}", file=sys.stderr)
#     else:
#         print(f"Words that occur most frequently in '{file_name}':")
#         for word, count in word_counts.most_common():
#             print(f"{word}: {count}")

# if __name__ == "__main__":
#     main()


#Exercise 159: Two Word Random Password (Solved, 39 Lines) While generating a password by selecting random characters usually creates one that is relatively secure, it also generally gives a password that is difficult to memorize. As an alternative, some systems construct a password by taking two English words and concatenating them. While this password may not be as secure, it is normally much easier to memorize. Write a program that reads a file containing a list of words, randomly selects two of them, and concatenates them to produce a new password. When producing the password ensure that the total length is between 8 and 10 characters, and that each word used is at least three letters long. Capitalize each word in the password so that the user can easily see where one word ends and the next one begins. Finally, your program should display the password for the user.

# import sys
# import random


# def main():
#     if len(sys.argv) != 2:
#         print("Error: Please provide at least one file name.", file=sys.stderr)
#         sys.exit(1)

#     file_name = sys.argv[1]

#     try:
#         with open(file_name, "r") as f:
#          words = [
#             word.strip().capitalize()
#             for word in f.read().split()
#             if len(word.strip()) >= 3 and word.strip().isalpha()]

#     except FileNotFoundError:
#        print(f"Error: File '{file_name}' not found.", file=sys.stderr)
#        sys.exit(1)
#     except Exception as e:
#         print(f"Error reading '{file_name}': {e}", file=sys.stderr) 
#         sys.exit(1)

#     if len(words) < 2:
#        print("Error: Not enough words in file.", file=sys.stderr)
#        sys.exit(1)


#     password = ""
#     attempts = 0


#     while not (8 <= len(password) <= 10) and attempts < 1000:
#       word1, word2 = random.sample(words, 2)
#       password = f"{word1}{word2}"
#       attempts += 1

#     if 8 <= len(password) <= 10:
#         print(f"Password: {password}")
#     else:
#         print("Error: Password not generated.")

# if __name__ == "__main__":
#     main()


#Exercise 163: Names that Reached Number One (Solved, 54 Lines) The baby names data set consists of over 200 files. Each file contains a list of 100 names, along with the number of times each name was used. Entries in the files are ordered from most frequently used to least frequently used. There are two files for each year: one containing names used for girls and the other containing names used for boys. The data set includes data for every year from 1900 to 2012. Write a program that reads every file in the data set and identifies all of the names that were most popular in at least one year. Your program should output two lists: one containing the most popular names for boys and the other containing the most popular names for girls. Neither of your lists should include any repeated values.

# import sys

# start = 1900
# end = 2013  

# boys = set()
# girls = set()

# for year in range(start, end):
#     b_filename = f"BabyNames/{year}_BoysNames.txt"
#     g_filename = f"BabyNames/{year}_GirlsNames.txt"

    
#     try:
#         with open(b_filename, "r") as f:
#             first_line = f.readline().strip()
#             if first_line:
#                 boys.add(first_line.split()[0])
#     except FileNotFoundError:
#         print(f"Warning: File '{b_filename}' missing.", file=sys.stderr)

    
#     try:
#         with open(g_filename, "r") as f:
#             first_line = f.readline().strip()
#             if first_line:
#                 girls.add(first_line.split()[0])
#     except FileNotFoundError:
#         print(f"Warning: File '{g_filename}' missing.", file=sys.stderr)

# print("Most popular boy names:")
# print(", ".join(sorted(boys)))

# print("\nMost popular girl names:")
# print(", ".join(sorted(girls)))