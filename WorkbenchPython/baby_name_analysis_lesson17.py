# #Exercise 163: Names that Reached Number One (Solved, 54 Lines) The baby names data set consists of over 200 files. Each file contains a list of 100 names, along with the number of times each name was used. Entries in the files are ordered from most frequently used to least frequently used. There are two files for each year: one containing names used for girls and the other containing names used for boys. The data set includes data for every year from 1900 to 2012. Write a program that reads every file in the data set and identifies all of the names that were most popular in at least one year. Your program should output two lists: one containing the most popular names for boys and the other containing the most popular names for girls. Neither of your lists should include any repeated values.

# import os 

# def get_number_of_names(data_dir):
#     boys_names = set()
#     girls_names = set()


#     for BabyNames in os.listdir(data_dir):
#         filepath = f'{data_dir}/{BabyNames}'

#         if not os.path.isfile(filepath):
#             continue

#         if 'Boys' in BabyNames:
#             with open(f'{data_dir}/{BabyNames}', 'r', encoding='utf-8') as file:
#                 first_line = file.readline()
#                 if first_line:
#                     top_names = first_line.split()[0]
#                     boys_names.add(top_names)

#         elif 'Girls' in BabyNames:
#             with open(f'{data_dir}/{BabyNames}', 'r', encoding='utf-8') as file:
#                 first_line = file.readline()
#                 if first_line:
#                     top_names = first_line.split()[0]
#                     girls_names.add(top_names)


#     return sorted(list(boys_names)), sorted(list(girls_names))

# print(get_number_of_names('BabyNames'))



#Exercise 164: Gender Neutral Names (56 Lines) Some names, like Ben, Jonathan and Andrew are normally only used for boys while names like Rebecca and Flora are normally only used for girls. Other names, like Chris and Alex, may be used for both boys and girls. Write a program that determines and displays all of the baby names that were used for both boys and girls in a year specified by the user. Your program should generate an appropriate message if there were no gender neutral names in the selected year. Display an appropriate error message if you do not have data for the year requested by the user. Additional details about the baby names data set are included in Exercise 163.


# import os

# def get_gender_neutral_names(data_dir, year):
#     str_year = str(year)
#     boys_file = None
#     girls_file = None


#     for filename in os.listdir(data_dir):
#         if str_year in filename:
#             if 'Boys' in filename:
#                 boys_file = os.path.join(data_dir, filename)
#             elif 'Girls' in filename:
#                 girls_file = os.path.join(data_dir, filename)   


#     boys_names = set()
#     girls_names = set()

#     with open(boys_file, 'r', encoding='utf-8') as file:
#         for line in file:
#             line_content = line.strip()
#             if line_content:
#                 name = line_content.split()[0]
#                 boys_names.add(name)
                


#     with open(girls_file, 'r', encoding='utf-8') as file:
#         for line in file:
#             line_content = line.strip()
#             if line_content:
#                 name = line_content.split()[0]
#                 girls_names.add(name)



#     gender_neutral = boys_names & girls_names


#     if not gender_neutral:
#         return f'No gender neutral names found in this {year}.'


#     return sorted(list(gender_neutral))

# year_input = input('Enter the year: ')
# try:
#     year = int(year_input)
#     result = get_gender_neutral_names('BabyNames', year)
#     print(result)
# except ValueError:
#     print('Invalid year')

#Exercise 165: Most Births in a given Time Period (76 Lines) Write a program that uses the baby names data set described in Exercise 163 to determine which names were used most often within a time period. Have the user supply the first and last years of the range to analyze. Display the boy’s name and the girl’s name given to the most children during the indicated years.

# import os


# def get_most_births(data_dir, start_year, end_year):
#     boy_counts = {}
#     girl_counts = {}
#     found_any_files = False

#     for year in range(start_year, end_year + 1):
#         str_year = str(year)

#         for filename in os.listdir(data_dir):
#             if str_year in filename:
#                 filepath = os.path.join(data_dir, filename)
#                 lower_name = filename.lower()

                
#                 if "boy" in lower_name:
#                     target_dict = boy_counts
#                 elif "girl" in lower_name:
#                     target_dict = girl_counts
#                 else:
#                     continue

#                 found_any_files = True

#                 with open(filepath, "r", encoding="utf-8") as file:
#                     for line in file:
#                         parts = line.strip().split()
                        
#                         if len(parts) >= 2:
#                             name = parts[0]
#                             count = int(parts[1].replace(",", ""))
#                             target_dict[name] = target_dict.get(name, 0) + count

    
#     if not found_any_files:
#         return f"No data found for years {start_year} to {end_year}."

    
#     top_boys = max(boy_counts, key=boy_counts.get) if boy_counts else "None"
#     top_girls = (
#         max(girl_counts, key=girl_counts.get) if girl_counts else "None"
#     )

#     return f"The most births from {start_year} to {end_year} were for {top_boys} and {top_girls}."


# if __name__ == "__main__":
#     y1 = input("Enter the first year: ")
#     y2 = input("Enter the last year: ")
#     try:
#         start_year = int(y1)
#         end_year = int(y2)
#         if start_year > end_year:
#             start_year, end_year = end_year, start_year

#         print(get_most_births("BabyNames", start_year, end_year))
#     except ValueError:
#         print("Invalid year")


#Exercise 166: Distinct Names (41 Lines) In this exercise, you will create a program that reads every file in the baby names data set described in Exercise 163. As your program reads the files, it should keep track of every distinct name used for a boy and every distinct name used for a girl. Then your program should output each of these lists of names. Neither of the lists should contain any repeated values.


# import os

# def get_distinct_names(data_dir):
#     boys_names = set()
#     girls_names = set()

#     for filename in os.listdir(data_dir):
#         filepath = os.path.join(data_dir, filename)
#         lower_name = filename.lower()

#         if "boy" in lower_name:
#             with open(filepath, "r", encoding="utf-8") as file:
#                 for line in file:
#                     parts = line.strip().split()
#                     if len(parts) >= 2:
#                         name = parts[0]
#                         boys_names.add(name)

#         elif "girl" in lower_name:
#             with open(filepath, "r", encoding="utf-8") as file:
#                 for line in file:
#                     parts = line.strip().split()
#                     if len(parts) >= 2:
#                         name = parts[0]
#                         girls_names.add(name)

#     return sorted(list(boys_names)), sorted(list(girls_names))

# print(f'total distinct boys names: {len(get_distinct_names("BabyNames")[0])}')
# print(f'total distinct girls names: {len(get_distinct_names("BabyNames")[1])}')


#Exercise 167: Spell Checker (Solved, 58 Lines) A spell checker can be a helpful tool for people who struggle to spell words correctly. In this exercise, you will write a program that reads a file and displays all of the words in it that are misspelled. Misspelled words will be identified by checking each word in the file against a list of known words. Any words in the user’s file that do not appear in the list of known words will be reported as spelling mistakes. The user will provide the name of the file to check for spelling mistakes as a command line argument. Your program should display an appropriate error message if the command line argument is missing. An error message should also be displayed if your program is unable to open the user’s file. Use your solution to Exercise 117 when creating your solution to this exercise so that words followed by a comma, period or other punctuation mark are not reported as spelling mistakes. Ignore the capitalization of the words when checking their spelling. Hint: While you could load all of the English words from the words data set into a list, searching a list is slow if you use Python’s in operator. It is much faster to check if a key is present in a dictionary, or if a value is present in a set. If you use a dictionary, the words will be the keys. The values can be the integer 0 (or any other value) because the values will never be used.


# import string
# import sys


# def load_words(dictionary_path):
#     known_words = set()
#     try:
#         with open(dictionary_path, "r", encoding="utf-8") as f:
#             for line in f:
#                 word = line.strip().lower()
#                 if word:
#                     known_words.add(word)
#         return known_words
#     except FileNotFoundError:
#         print(f"Error: Dictionary file '{dictionary_path}' not found.")
#         sys.exit(1)


# def clean_word(word):
    
#     return word.strip(string.punctuation).lower()


# def spell_check(file_to_check, known_words):
#     try:
#         misspelled = set()
#         with open(file_to_check, "r", encoding="utf-8") as f:
#             for line in f:
#                 for word in line.split():
#                     cleaned = clean_word(word)
                    
#                     if cleaned and cleaned not in known_words:
#                         misspelled.add(cleaned)

#         if misspelled:
#             print(f"Misspelled words in '{file_to_check}':")
#             for word in sorted(misspelled):
#                 print(word)
#         else:
#             print("No spelling mistakes found.")

#     except FileNotFoundError:
#         print(f"Error: Could not open file '{file_to_check}'.")


# if __name__ == "__main__":
#     if len(sys.argv) < 2:
#         print("Usage: py <script_name>.py <filename>")
#         sys.exit(1)

#     dictionary_file = "words.txt"
#     words_set = load_words(dictionary_file)
#     target_file = sys.argv[1]

#     spell_check(target_file, words_set)


#Exercise 168: Repeated Words (61 Lines) Spelling mistakes are only one of many different kinds of errors that might appear in a written work. Another error that is common for some writers is a repeated word. For example, an author might inadvertently duplicate a word, as shown in the following sentence: At least one value must be entered entered in order to compute the average. Some word processors will detect this error and identify it when a spelling or grammar check is performed. 124 7 Files and Exceptions In this exercise you will write a program that detects repeated words in a text file. When a repeated word is found your program should display a message that contains the line number and the repeated word. Ensure that your program correctly handles the case where the same word appears at the end of one line and the beginning of the following line, as shown in the previous example. The name of the file to examine will be provided as the program’s only command line argument. Display an appropriate error message if the user fails to provide a command line argument, or if an error occurs while processing the file.

# import sys

# def repeated_words(file_to_check):
#     try:
#         with open(file_to_check, "r", encoding="utf-8") as f:
#             lines = f.readlines()
#     except OSError:
#         print(f"Error: Could not open file '{file_to_check}'.")
#         return

#     previous_word = None
#     line_number = 0

#     for line in lines:
#         line_number += 1
#         words = line.split()
#         if not words:
#             previous_word = None
#             continue

#         print(f"DEBUG line {line_number}: previous_word={previous_word!r}, words={words}")  

#         if previous_word is not None and previous_word == words[0]:
#             print(f"Line {line_number}: {words[0]}")

#         for i in range(len(words) - 1):
#             if words[i] == words[i + 1]:
#                 print(f"Line {line_number}: {words[i]}")

#         previous_word = words[-1]


# if __name__ == "__main__":
#     if len(sys.argv) < 2:
#         print("Usage: py <script_name>.py <filename>")
#         sys.exit(1)

#     target_file = sys.argv[1]
#     repeated_words(target_file)