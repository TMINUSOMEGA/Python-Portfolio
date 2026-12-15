#Get the sum of theses numbers and equal it into one number lets say + + + + and then = 44 but do it without for function. But without that will return None so It have to print a number.


# def list_sum(mylist):
#     if mylist == []:
#         return 0
#     else:
#         return mylist[0] + list_sum(mylist[1:])
# print(list_sum([7, 5, 10, 6, 8, 8]))


#Write a recursive function without using for loop or returning None. Find the same numbers in the list for example ([7, 5, 10, 6, 8, 8])) 8 and 8 is the same. Print only the same numbers.

# def list_same(mylist):
#     if mylist == []:
#         return []
#     elif mylist[0] % 2 == 0:
#         return [mylist[0]] + list_same(mylist[1:])
#     else:
#         return list_same(mylist[1:])

# print(list_same([7, 5, 10, 6, 8, 8]))
#Write a program that will print 12 times A and B 4 times and A 6 times and B 1 times.

# def decode(mylist):
#     if mylist == []:
#         return []
#     else:
#         count = mylist[0]
#         letter = mylist[1]
#         return [letter] * count + decode(mylist[2:])

# print(decode([12, 'A', 4, 'A', 6, 'B', 1, 'B']))

# Write a program that will take numbers from list print(prime_list([1, [2, 3], [4 [5, [6, 7]]], [[[8, 9] [10]]]])) and make it clean list like [1, 2, 3, 4, 5, 6, 7, 8, 9, 10].


def prime_list(mylist):
    if mylist == []:
        return []
    elif isinstance(mylist[0], list):
        return prime_list(mylist[0]) + prime_list(mylist[1:])
    else:
        return [mylist[0]] + prime_list(mylist[1:])

closed_list = ([1, [2, 3], [4, [5, [6, 7]]], [[[8], 9], [10]]])
print(prime_list(closed_list))

