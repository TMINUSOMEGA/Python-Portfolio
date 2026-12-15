# Exercise 136: Reverse Lookup (Solved, 45 Lines) Write a function named reverseLookup that finds all of the keys in a dictionary that map to a specific value. The function will take the dictionary and the value to search for as its only parameters. It will return a (possibly empty) list of keys from the dictionary that map to the provided value. Include a main program that demonstrates the reverseLookup function as part of your solution to this exercise. Your program should create a dictionary and then show that the reverseLookup function works correctly when it returns multiple keys, a single key, and no keys. Ensure that your main program only runs when the file containing your solution to this exercise has not been imported into another program.


# def reverseLookup(dictionary, value):
#     keys = []
#     for key in dictionary:
#         if dictionary[key] == value:
#             keys.append(key)
#     return keys

# def main():
#     data = {
#         'name' : 'John',
#         'age': 25,
#         'city': 'New York',
#         'hometown': 'New York'
#  }

#     print("Multiple matches:", reverseLookup(data, 'New York'))
#     print("Single match:", reverseLookup(data, 'John'))
#     print("No matches:", reverseLookup(data, 'New York City'))

# if __name__ == '__main__':
#     main()


# Exercise 137: Two Dice Simulation (Solved, 43 Lines) In this exercise you will simulate 1,000 rolls of two dice. Begin by writing a function that simulates rolling a pair of six-sided dice. Your function will not take any parameters. It will return the total that was rolled on two dice as its only result. Write a main program that uses your function to simulate rolling two six-sided dice 1,000 times. As your program runs, it should count the number of times that each total occurs. Then it should display a table that summarizes this data. Express the frequency for each total as a percentage of the number of rolls performed. Your program should also display the percentage expected by probability theory for each total. Sample output is shown below. Total Simulated Expected Percent Percent 22.90 2.78 36.90 5.56 49.40 8.33 5 11.90 11.11 6 14.20 13.89 7 14.20 16.67 8 15.00 13.89 9 10.50 11.11 10 7.90 8.33 11 4.50 5.56 12 2.60 2.78

# import random
# def rollTwoDice():
#     return random.randint(1, 6) + random.randint(1, 6)

# def main():
#     totals = []
#     for i in range(1000):
#         totals.append(rollTwoDice())

#     print(f"{'Total':<8}{'Simulated %':<15}{'Expected %':<15}")

#     for total in range(2, 13):
#         simulated = (totals.count(total) / 1000) * 100
#         ways = 6 - abs(total - 7)
#         expected = (ways / 36) * 100
#         print(f"{total:<8}{simulated:<15.2f}{expected:<15.2f}")

# if __name__ == '__main__':
#     main()

# Exercise 138: Text Messaging (21 Lines) On some basic cell phones, text messages can be sent using the numeric keypad. Because each key has multiple letters associated with it, multiple key presses are needed for most letters. Pressing the number once generates the first character listed for that key. Pressing the number 2, 3, 4 or 5 times generates the second, third, fourth or fifth character. Key Symbols 1 .,?!: 2 ABC 3 DEF 4 GHI 5 JKL 6 MNO 7 PQRS 8 TUV 9 WXYZ 0 space Write a program that displays the key presses needed for a message entered by the user. Construct a dictionary that maps from each letter or symbol to the key presses needed to generate it. Then use the dictionary to create and display the presses needed for the user’s message. For example, if the user enters Hello, World! then your program should output 4433555555666110966677755531111. Ensure that your program handles both uppercase and lowercase letters. Ignore any characters that aren’t listed in the table above such as semicolons and parentheses.

# def create_keypress_map():
#    key_layout = {
#         '1': '.,?!:',
#         '2': 'ABC',
#         '3': 'DEF',
#         '4': 'GHI',
#         '5': 'JKL',
#         '6': 'MNO',
#         '7': 'PQRS',
#         '8': 'TUV',
#         '9': 'WXYZ',
#         '0': ' '
#     }
#    mapping = {}
#    for key, characters in key_layout.items():
#        for index, char in enumerate(characters):
#            mapping[char] = key * (index + 1)
#    return mapping

# def main():
#     key_map = create_keypress_map()
#     message = input("Enter a message: ").upper()

#     result = ""
#     for char in message:
#         if char in key_map:
#             result += key_map[char]
#     print(result)

# if __name__ == '__main__':  
#     main()
   

# Exercise 139: Morse Code (15 Lines) Morse code is an encoding scheme that uses dashes and dots to represent digits and letters. In this exercise, you will write a program that uses a dictionary to store the mapping from these symbols to Morse code. Use a period to represent a dot, and a hyphen to represent a dash. The mapping from characters to dashes and dots is shown in Table 6.1. Your program should read a message from the user. Then it should translate all of the letters and digits in the message to Morse code, leaving a space between each sequence of dashes and dots. Your program should ignore any characters that are not listed in the previous table. The Morse code for Hello, World! is shown below: .... . .-.. .-.. --- .-- --- .-. .-.. -..

# MORSE_MAP = {
#     'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..', 'E': '.',
#     'F': '..-.', 'G': '--.', 'H': '....', 'I': '..', 'J': '.---',
#     'K': '-.-', 'L': '.-..', 'M': '--', 'N': '-.', 'O': '---',
#     'P': '.--.', 'Q': '--.-', 'R': '.-.', 'S': '...', 'T': '-',
#     'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-', 'Y': '-.--',
#     'Z': '--..', '0': '-----', '1': '.----', '2': '..---',
#     '3': '...--', '4': '....-', '5': '.....', '6': '-....',
#     '7': '--...', '8': '---..', '9': '----.'
# }

# def main():
#     message = input("Enter a message: ").upper()
#     result = []

#     for char in message:
#         if char in MORSE_MAP:
#             result.append(MORSE_MAP[char])

#     print(" ".join(result))

# if __name__ == '__main__':  
#     main()

# Exercise 143: Anagrams (Solved, 39 Lines) Two words are anagrams if they contain all of the same letters, but in a different order. For example, “evil” and “live” are anagrams because each contains one “e”, one “i”, one “l”, and one “v”. Create a program that reads two strings from the user, determines whether or not they are anagrams, and reports the result.

# def get_char_counts(s):
#     counts = {}
#     for char in s:
#         counts[char] = counts.get(char, 0) + 1
#     return counts

# def main():
#     word1 = input("Enter first word: ")
#     word2 = input("Enter second word: ")

#     if get_char_counts(word1) == get_char_counts(word2):
#         print(f"{word1} and {word2} are anagrams")
#     else: 
#         print(f"{word1} and {word2} are not anagrams")

# if __name__ == '__main__':
#     main()


# #Exercise 144: Anagrams Again (48 Lines) The notion of anagrams can be extended to multiple words. For example, “William Shakespeare” and “I am a weakish speller” are anagrams when capitalization and spacing are ignored. Extend your program from Exercise 143 so that it is able to check if two phrases are anagrams. Your program should ignore capitalization, punctuation marks and spacing when making the determination.

# def get_char_counts(phrases):
#     counts = {}
#     for char in phrases.lower():
#         if char.isalpha():
#             counts[char] = counts.get(char, 0) + 1
#     return counts

# def main():
#     phrase1 = input("Enter first phrase: ")
#     phrase2 = input("Enter second phrase: ")
    
    
#     if get_char_counts(phrase1) == get_char_counts(phrase2):
#         print(f"{phrase1} and {phrase2} are anagrams")
#     else: 
#         print(f"{phrase1} and {phrase2} are not anagrams")

# if __name__ == '__main__':
#     main()

