# 151, 152, 153, 156, 159 տնային

# def head(filename):
#     try:
#         with open(filename, 'r', encoding='utf-8') as file:
#             mylist = file.readlines()[:10]
#         return ''.join(mylist)
#     except FileNotFoundError:
#         return 'No file'
# print(head('users.txt'))

# def cat(file1, file2):
#     try:
#         with open(file1, 'r', encoding='utf-8') as file_1:
#             with open(file2, 'a', encoding='utf-8') as file_2:
#                 file_2.write(file_1.read())
#         return 'Success'
#     except FileNotFoundError:
#         return 'Error'
# print(cat('users.txt', 'test.txt'))


# def numeric(filename):
#     try:
#         with open(filename, 'r', encoding='utf-8') as file:
#             mylist = file.readlines()
#         for i in range(len(mylist)):
#             mylist[i] = f'{i + 1}). {mylist[i]}'
#         with open(filename, 'w', encoding='utf-8') as file:
#             file.write(''.join(mylist))
#         return 'Ok'
#     except FileNotFoundError:
#         return 'Error'
# print(numeric('users.txt'))

# summ = 0
# with open('doc.txt', 'r') as file:
#     for i in file.read():
#         if i.isdigit():
#             summ += int(i)
# print(summ)


# import random

# with open('doc.txt', 'r', encoding='utf-8') as file:
#     mylist = file.read().replace('\n', '').split(' ')

# while True:
#     word1 = random.choice(mylist)
#     word2 = random.choice(mylist)
#     if len(word1) < 3:
#         continue
#     if len(word2) < 3:
#         continue
#     print(word1.title() + word2.title())
#     break


# text = 'yhtiujahgfbaennheyqiaas jfojnaujkkq'
# vowels = 'aeiou'
# i = 0
# j = 0
# while True:
#     if i == len(text) and j < len(vowels):
#         print(False)
#         break
#     elif j == len(vowels) and i < len(text):
#         print(True)
#         break
#     if text[i] == vowels[j]:
#         i += 1
#         j += 1
#     else:
#         i += 1


# with open('doc.txt', 'r', encoding='utf-8') as file:
#     text = file.read().replace('\n', '').split(' ')
# for i in text:
#     if text.count(i) > 1:
#         print(i)



import os

for i in os.listdir('BabyNames'):
    if 'Boys' in i:
        with open(f'BabyNames/{i}', 'r', encoding='utf-8') as file:
            print(file.read())