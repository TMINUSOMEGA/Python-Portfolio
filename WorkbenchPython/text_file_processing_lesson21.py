# x = int(input('Enter the x: '))
# y = int(input('Enter the y: '))
# print(x / y)


# print('Print Hello')

# try:
#     x = int(input('Enter x: '))
#     y = int(input('Enter y: '))
#     print(x / y)
# except Exception as e:
#     print('Error - ', type(e).__name__)

# try:
#     x = int(input('Enter x: '))
#     y = int(input('Enter y: '))
#     print(x / y)
# except ZeroDivisionError:
#     print('Zeroi mi bajaneq: ')
# except ValueError:
#     print('Mutqagreq tiv: ')
# else:
#     print('Error chkar')
# finally:
#     print('Inchel lini tpelu em')


# with open('names.txt', 'w') as f:
#     f.write('Arsen')

# with open('names.txt', 'r') as f:
#     f.write('Arsen')

# with open('names.txt', 'a') as f:
#     f.write('Arsen')

# f = open(file='names.txt', mode='r', encoding='utf-8')
# print(f.read())
# f.close()


# try:
#     with open('names.txt', 'r', encoding='utf-8') as f:
#         content = f.read()
#         for i in range(7):
#             print(content[i])

# except Exception as error:
#     print(f'Error = {type(error).__name__}')
# else:
#     print('Error chkar code-um')
# finally:
#     print('End Code')



# try:
#     with open('some.txt', 'w') as f:
#         for i in range(60):
#             f.write('Hello\n')
# except Exception as error:
#     print(error)



# def head(filename):
#     try:
#         with open(filename, 'r') as f:
#             content = f.read()
#             lines = content.split('\n')
#             for line in lines[:10]:
#                 print(line)
#     except Exception as error:
#         print(f'Error = {error}')

# head('info.txt')


# def head(filename):
#     with open(filename) as f:
#         for i in range(10):
#             print(f.readline(), end='')

# head(input("Enter a file name: "))


# def tail(filename):
#     pass

# tail(input('Enter a file name: '))


# def tail(filename):
#     with open(filename) as f:
#         lines = f.read().split('\n')
#         for line in lines[-10::]:
#             print(line)

# tail(input("Enter a file name: "))

# def tail(filename):
#     with open(filename, "r") as f:
#             line = f.readlines()
#             for line in line[-10:]:
#                 print(line, end='')

# tail("info.txt")

# with open('some.txt', 'r') as f:
#     print(f.read().split('\n')[-10:])



# def count_numbers(filename):
#     with open(filename, "r") as f:
#         count = 0
#         for line in f:
#             count += len(line.split())
#         return count

# print(count_numbers("info.txt"))


# with open('info.txt', 'r', encoding='utf-8') as fail:
#     mylist = fail.read()
#     count = 0
#     for i in mylist:
#         if i.isdigit():
#             count +=1
# print(count)


# vowels = 0 #dzayn
# consonant = 0 #baghadzayn
# digit = 0 #tver
# symbols = 0 #simvol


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
#             elif line.isdigit():
#                 digits += 1

#             else:
#                 symbols += 1

#         return vowels, consonants, digits, symbols
    
# print(count_all("info.txt"))



# def word_counter(filename):
#     with open(filename, 'r') as f:
#         words_count = {}
#         content = f.read()
#         words = content.split()
#         for word in words:
#             word = word.strip('.')
#             if word not in words_count:
#                 words_count[word] = 1
#             else:
#                 words_count[word] += 1

#         return words_count


# words = word_counter('info.txt')

# for key, value in words.items():
#     print(f'{key} - {value}')




# with open('info.txt', 'r', encoding='utf-8') as fail:
#     mylist = fail.read()
#     word_count = {}
#     words = mylist.split()
#     for word in words:
#         if word not in word_count:
#             word_count[word] = 1
#         else:
#             word_count[word] += 1


# for key, value in word_count.items():
#     print(f'{key} - {value}')


# def max_word(filename):
#     with open(filename, 'r') as f:
#         print(max(f.read().split(), key=len))

# max_word('info.txt')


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



# start = 1900
# end = 2013

# boys = set()
# girls = set()

# for year in range(start, end):

#     b_filename = f"BabyNames/{year}_BoysNames.txt"
#     g_filename = f"BabyNames/{year}_GirlsNames.txt"

#     with open(b_filename, 'r') as f:
#         first_line = f.readline()
#         name = first_line.split()[0]
#         boys.add(name)

#     with open(g_filename, 'r') as f:
#             first_line = f.readline()
#             name = first_line.split()[0]
#             girls.add(name)

# print(f'boys = {boys}')
# print(f'girls = {girls}')


    