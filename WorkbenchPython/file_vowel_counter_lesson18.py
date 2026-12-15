#50. [9 marks] Using the function you wrote in the previous question, create a program that counts the number of vowels in a file (recall that the letters a, e, i, o and u are vowels). Your program should read the name of the file from the user (with an appropriate prompt), determine the number of vowels, and then display the total number of vowels in the file with an appropriate message. Ensure that the count that is reported considers both upper and lower case letters. You may find it useful to use the upper() method for strings. When applied to a string, it returns a new copy of the string with all letters converted to upper case.

def count_vowels(filename):
    vowels = 0
    file = open(filename, "r")
    for line in file:
        for char in line:
            if char.lower() in "aeiou":
                vowels += 1
    return vowels

print(count_vowels("sample.txt"))
