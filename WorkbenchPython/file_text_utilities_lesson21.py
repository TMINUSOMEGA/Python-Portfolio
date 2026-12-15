#Exercise 1: Write a function that in MacOS there's a command called "head" that you type in the terminal and it shows the first 10 lines of a file. Write a program that uses the head command in Windows to display the first 10 lines of the file you enter by the user.

# def head(filename):
#     with open(filename, "r") as f:
#         for _ in range(10):
#             line = f.readlines()
#             if not line:
#                 break
#             print(line, end='')

# head("info.txt")

#Exercise 2: Write a function that in MacOS there's a command called "tail" that you type in the terminal and it shows the last 10 lines of a file. Write a program that uses the tail command in Windows to display the last 10 lines of the file you enter by the user.

# def tail(filename):
#     with open(filename, "r") as f:
#             line = f.readlines()
#             for line in line[-10:]:
#                 print(line, end='')

# tail("info.txt")


#Exercise 3: Read how many numbers are in the file you enter by the user. Write a program that reads the file and displays the number of numbers in it There should be 13 numbers in the file info.txt.



# def count_numbers(filename):
#     with open(filename, "r") as f:
#         count = 0
#         for line in f:
#             count += len(line.split())
#         return count

# print(count_numbers("info.txt"))



#Exercise 4: Read how many numbers are in the file IsDigit Write a program that reads the file and displays the number of numbers in it.

# def count_numbers(filename):
#     with open(filename, "r") as f:
#         mylist = f.read()
#         count = 0
#         for line in mylist:
#             if line.isdigit():
#                 count += 1
#         return count
# print(count_numbers("info.txt"))


#Exercise 5: Write a program that reads vowels, consonants, digits, and symbols from the file. AEIOU

# def count_all(filename):
#     with open(filename, "r") as f:
#         mylist = f.read()
#         vowels_letter = "aeiou"
#         vowels = 0
#         consonants = 0
#         digits = 0
#         symbols = 0
#         for line in mylist:
#             if line.isalpha():
#                 if line.lower() in vowels_letter:
#                     vowels += 1
#                 else:
#                     consonants += 1
#             elif line.isspace():
#                 continue
#             elif line.isdigit():
#                 digits += 1
#             else:
#                 symbols += 1
#         return vowels, consonants, digits, symbols
# print(count_all("info.txt"))


#Exercise 6: Write a program that reads inside the file info.txt and finds words and counts them how many times they appear in the file for Example Python is 4 times in the file. Remember only WORDS are counted not these , . numbers etc.. only WORDS Alpha. The output is like Python : 4 Is : 1 The: 12 etc..

# with open("info.txt", "r", encoding ="utf-8") as file:
#     mylist = file.read()
#     word_count = {}
#     words = mylist.split()
#     for word in words:
#         if word not in word_count:
#             word_count[word] = 1
#         else:
#             word_count[word] += 1

# for key, value in word_count.items():
#     print(key, ":", value)


#Exercise 7: Find the longest word in the file info.txt.

# def longest_word(filename):
#     with open(filename, "r", encoding ="utf-8") as file:
#         mylist = file.read()
#         words = mylist.split()
#         longest_word = ""
#         for word in words:
#             if len(word) > len(longest_word):
#                 longest_word = word
#         return longest_word
# print(longest_word("info.txt"))

#===================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================


# def max_word(filename):
#     with open(filename, "r", encoding ="utf-8") as file:
#         print(max(file.read().split(), key=len))

# max_word("info.txt")

