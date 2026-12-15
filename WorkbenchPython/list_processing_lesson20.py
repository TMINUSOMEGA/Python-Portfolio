# def solver(money, coin):
#     if money == 0 and coin == 0:
#         return True
#     elif money <= 0 and coin > 0 or coin < 0:
#         return False
#     else:
#         return solver(money - 25, coin - 1) or solver(money - 10, coin - 1) or solver(money - 5, coin - 1)

# print(solver(100, 5)) # 25 + 25 + 25 + 2
# #25$, 10$, 5$
# #money, 7


# import time
# def solver(mylist, count=1, new_list=[]):
#     print(f'mylist = {mylist}')
#     print(f'count = {count}')
#     print(f'new_list = {new_list}')
#     print('-'*50)
#     time.sleep(0.5)
#     if len(mylist) == 1 and len(new_list) == 0:
#         return [count]
#     elif len(mylist) == 1:
#         new_list.append(count)
#         return solver(mylist=new_list, count=1, new_list=[])
#     elif mylist[0] == mylist[1]:
#         return solver(mylist[1:], count + 1, new_list)
#     else:
#         new_list.append(count)
#         return solver(mylist[1:], count=1, new_list=new_list)
# mylist = [1, 1, 2, 1, 1, 1, 4, 5, 6, 1, 2, 1, 1]
# print(solver(mylist))



# def solution(number):
#     summ = 0
#     for i in range(number):
#         if i % 3 == 0 or i % 5 == 0:
#             summ += i
            
#     return summ


# for i in range(1000000):
#     print(i)
# print('End')


# def func(x, y):
#     print(x + y)
#     return x + y


# a = 4
# b = 5
# c = func(a, b)
# print(c)


# x = 5
# y = 4

# if x > y:
#     pass
# elif x == y:
#     print('a + b')