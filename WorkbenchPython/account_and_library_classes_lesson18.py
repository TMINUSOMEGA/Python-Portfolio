# #Read inside a file and count how many words are there each Radish 2 Carrot 4 Apple 1 for example. And then output it in the same file in there as Radish 2 Carrot 4 Apple 1 below the words. Like writes them in there when running terminal. And keep in mind all the words inside the file needs to be deleted and then write it again.

# with open('words.txt', 'r', encoding='utf-8') as file:
#     mylist = file.read().replace('\n', ' ').split()

# file_count = {}

# for i in mylist:
#     if i in file_count:
#         file_count[i] += 1
#     else:
#         file_count[i] = 1

# for i in file_count:
#     print(i, file_count[i])

# file = open('words.txt', 'w', encoding='utf-8')
# file.write(str(file_count))
# file.close()\



# class BankAccount:
#     def __init__(self, account_number, balance=0, transactions=[]):
#         self.__account_number = account_number
#         self.__balance = balance
#         self.transactions = transactions

#     def deposit(self, amount):
#         self.__balance += amount
#         self.transactions.append(f'Deposit: +${amount}')

#     def withdraw(self, amount):
#         if self.__balance >= amount:
#             self.__balance -= amount
#             self.transactions.append(f'Withdraw: -${amount}')

#     def transfer(self, other_account, amount):
#         if self.__balance >= amount:
#             self.__balance -= amount
#             other_account.__balance += amount
#             self.transactions.append(f'Transfer to {other_account.__account_number}: -${amount}')
#             other_account.transactions.append(f'Transfer from {self.__account_number}: +${amount}')

#     def generate_statement(self):
#         print(self.transactions)

#     def get_balance(self):
#         print(self.__balance)

#     def clear_transactions(self):
#         self.transactions.clear()

# acc1 = BankAccount('184168546', 1000)
# acc2 = BankAccount('5548584646', 5000)



# class LibrarySystem:
#     def __init__(self, library_name, total_books=0, catalog=[]):
#         self.__library_name = library_name
#         self.__total_books = total_books
#         self.catalog = catalog

#     def add_book(self, book_name):
#         self.__total_books += 1
#         self.catalog.append(f'Added: +${book_name}')

#     def borrow_book(self, book_name):
#         if self.__total_books > 0:
#             self.__total_books -= 1
#             self.catalog.append(f'Borrowed: +${book_name}')

#     def transfer_book(self, other_library, book_name):
#         if self.__total_books > 0:
#             self.__total_books -= 1
#             other_library.__total_books += 1
#             self.catalog.append(f'Transfer to {other_library.__library_name}: +${book_name}')
#             other_library.catalog.append(f'Transfer from {self.__library_name}: -${book_name}')

#     def generate_report(self):
#         print(self.catalog)

#     def get_total_books(self):
#         print(self.__total_books)

#     def clear_catalog(self):
#         self.catalog.clear()


# library1 = LibrarySystem('L1', 15)
# library2 = LibrarySystem('L2', 10)

# library1.add_book('Kids')
# library2.add_book('AAA')


# library2.transfer_book(library1, 'AAA')

# library1.generate_report()
# library2.generate_report()

# library1.get_total_books()