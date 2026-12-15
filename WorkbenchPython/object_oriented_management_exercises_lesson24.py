# Exercise 1 - Library Management System

# class Library:

#     def __init__(self, name):
#         if not isinstance(name, str) or name.strip() == "":
#             raise ValueError("Library name must be a non-empty string.")
#         self.name = name
#         self.books = {}  

#     def _check_title(self, title):
#         if not isinstance(title, str) or title.strip() == "":
#             raise ValueError("Book title must be a non-empty string.")

#     def add_book(self, title):
#         self._check_title(title)
#         if title in self.books:
#             raise ValueError(f"Book '{title}' already exists.")
#         self.books[title] = True

#     def remove_book(self, title):
#         self._check_title(title)
#         if title not in self.books:
#             raise ValueError(f"Book '{title}' does not exist.")
#         del self.books[title]

#     def borrow_book(self, title):
#         self._check_title(title)
#         if title not in self.books:
#             raise ValueError(f"Book '{title}' does not exist.")
#         if not self.books[title]:
#             raise ValueError(f"Book '{title}' is already borrowed.")
#         self.books[title] = False

#     def return_book(self, title):
#         self._check_title(title)
#         if title not in self.books:
#             raise ValueError(f"Book '{title}' does not exist.")
#         if self.books[title]:
#             raise ValueError(f"Book '{title}' was not borrowed.")
#         self.books[title] = True

#     def display_available_books(self):
#         print(f"Available books in {self.name}:")
#         found = False
#         for title in self.books:
#             if self.books[title]:
#                 print(f"  {title}")
#                 found = True
#         if not found:
#             print("  (none)")


# def main():
#     library = Library("City Library")

#     library.add_book("1984")
#     library.add_book("Dune")
#     library.add_book("Hamlet")

#     try:
#         library.add_book("Dune")
#     except ValueError as error:
#         print("Error:", error)

#     library.borrow_book("Dune")

#     try:
#         library.borrow_book("Dune")
#     except ValueError as error:
#         print("Error:", error)

#     try:
#         library.borrow_book("Missing Book")
#     except ValueError as error:
#         print("Error:", error)

#     library.display_available_books()

#     library.return_book("Dune")
#     library.remove_book("Hamlet")
#     library.display_available_books()


# if __name__ == "__main__":
#     main()


# --------------------------------------------------------------------------------

# Exercise 2 - Student Management System

# class Student:

#     def __init__(self, name, student_id):
#         if not isinstance(name, str) or name.strip() == "":
#             raise ValueError("Name must be a non-empty string.")
#         self.name = name
#         self.student_id = student_id
#         self.grades = []

#     def add_grade(self, grade):
#         if isinstance(grade, bool) or not isinstance(grade, (int, float)):
#             raise ValueError("Grade must be a number.")
#         if grade < 0 or grade > 100:
#             raise ValueError("Grade must be between 0 and 100.")
#         self.grades.append(grade)

#     def remove_grade(self, grade):
#         if grade not in self.grades:
#             raise ValueError(f"Grade {grade} not found.")
#         self.grades.remove(grade)

#     def calculate_average(self):
#         if len(self.grades) == 0:
#             return None
#         return sum(self.grades) / len(self.grades)

#     def highest_grade(self):
#         if len(self.grades) == 0:
#             return None
#         return max(self.grades)

#     def lowest_grade(self):
#         if len(self.grades) == 0:
#             return None
#         return min(self.grades)

#     def has_passed(self):
#         average = self.calculate_average()
#         if average is None:
#             return False
#         return average >= 60


# def show(student):
#     print(f"Student: {student.name} (ID {student.student_id})")
#     print("Grades:", student.grades)
#     average = student.calculate_average()
#     if average is None:
#         print("No grades yet.")
#     else:
#         print(f"Average: {average:.2f}")
#         print("Highest:", student.highest_grade())
#         print("Lowest:", student.lowest_grade())
#     print("Passed:", student.has_passed())


# def main():
#     student = Student("Anna", 1)
#     student.add_grade(90)
#     student.add_grade(75)
#     student.add_grade(60)
#     student.add_grade(85)
#     student.remove_grade(60)
#     show(student)

#     try:
#         student.add_grade(150)
#     except ValueError as error:
#         print("Error:", error)

#     print()
#     empty_student = Student("Ben", 2)
#     show(empty_student)


# if __name__ == "__main__":
#     main()

# --------------------------------------------------------------------------------

# Exercise 3 - Bank Account

# class BankAccount:

#     def __init__(self, owner, initial_balance):
#         if not isinstance(owner, str) or owner.strip() == "":
#             raise ValueError("Owner name must be a non-empty string.")
#         if isinstance(initial_balance, bool) or not isinstance(initial_balance, (int, float)):
#             raise ValueError("Initial balance must be a number.")
#         if initial_balance < 0:
#             raise ValueError("Initial balance cannot be negative.")
#         self.owner = owner
#         self.balance = initial_balance
#         self.history = [f"Initial balance: {initial_balance}"]

#     def _check_amount(self, amount):
#         if isinstance(amount, bool) or not isinstance(amount, (int, float)):
#             raise ValueError("Amount must be a number.")
#         if amount <= 0:
#             raise ValueError("Amount must be greater than 0.")

#     def deposit(self, amount):
#         self._check_amount(amount)
#         self.balance += amount
#         self.history.append(f"Deposit: +{amount}")

#     def withdraw(self, amount):
#         self._check_amount(amount)
#         if amount > self.balance:
#             raise ValueError("Insufficient funds.")
#         self.balance -= amount
#         self.history.append(f"Withdraw: -{amount}")

#     def transfer(self, other_account, amount):
#         if not isinstance(other_account, BankAccount):
#             raise ValueError("The target must be a BankAccount.")
#         if other_account is self:
#             raise ValueError("Cannot transfer to the same account.")
#         self._check_amount(amount)
#         if amount > self.balance:
#             raise ValueError("Insufficient funds.")
#         self.balance -= amount
#         other_account.balance += amount
#         self.history.append(f"Transfer to {other_account.owner}: -{amount}")
#         other_account.history.append(f"Transfer from {self.owner}: +{amount}")

#     def display_balance(self):
#         print(f"{self.owner}'s balance: {self.balance:.2f}")

#     def display_history(self):
#         print(f"Transaction history for {self.owner}:")
#         for record in self.history:
#             print(f"  {record}")


# def main():
#     alice = BankAccount("Alice", 500)
#     bob = BankAccount("Bob", 100)

#     alice.deposit(200)
#     alice.withdraw(100)
#     alice.transfer(bob, 150)

#     try:
#         alice.withdraw(10000)
#     except ValueError as error:
#         print("Error:", error)

#     try:
#         alice.deposit(-5)
#     except ValueError as error:
#         print("Error:", error)

#     try:
#         alice.deposit("abc")
#     except ValueError as error:
#         print("Error:", error)

#     try:
#         BankAccount("Eve", -50)
#     except ValueError as error:
#         print("Error:", error)

#     print()
#     alice.display_balance()
#     bob.display_balance()
#     print()
#     alice.display_history()
#     bob.display_history()


# if __name__ == "__main__":
#     main()

# --------------------------------------------------------------------------------

# Exercise 4 - Shopping Cart

# class ShoppingCart:

#     def __init__(self):
#         self.products = {}  
#     def _check_name(self, name):
#         if not isinstance(name, str) or name.strip() == "":
#             raise ValueError("Product name must be a non-empty string.")

#     def _check_price(self, price):
#         if isinstance(price, bool) or not isinstance(price, (int, float)):
#             raise ValueError("Price must be a number.")
#         if price < 0:
#             raise ValueError("Price cannot be negative.")

#     def _check_quantity(self, quantity):
#         if isinstance(quantity, bool) or not isinstance(quantity, int):
#             raise ValueError("Quantity must be a whole number.")
#         if quantity < 0:
#             raise ValueError("Quantity cannot be negative.")

#     def add_product(self, name, price, quantity):
#         self._check_name(name)
#         self._check_price(price)
#         self._check_quantity(quantity)
#         if quantity == 0:
#             raise ValueError("Quantity must be at least 1.")
#         if name in self.products:
#             self.products[name]["quantity"] += quantity
#         else:
#             self.products[name] = {"price": price, "quantity": quantity}

#     def remove_product(self, name):
#         if name not in self.products:
#             raise ValueError(f"Product '{name}' is not in the cart.")
#         del self.products[name]

#     def update_quantity(self, name, quantity):
#         if name not in self.products:
#             raise ValueError(f"Product '{name}' is not in the cart.")
#         self._check_quantity(quantity)
#         if quantity == 0:
#             del self.products[name]
#         else:
#             self.products[name]["quantity"] = quantity

#     def calculate_total(self):
#         total = 0
#         for name in self.products:
#             total += self.products[name]["price"] * self.products[name]["quantity"]
#         return total

#     def most_expensive_product(self):
#         if len(self.products) == 0:
#             return None
#         best_name = None
#         for name in self.products:
#             if best_name is None or self.products[name]["price"] > self.products[best_name]["price"]:
#                 best_name = name
#         return best_name

#     def empty_cart(self):
#         self.products.clear()

#     def display_cart(self):
#         if len(self.products) == 0:
#             print("The cart is empty.")
#             return
#         print("Cart:")
#         for name in self.products:
#             product = self.products[name]
#             print(f"  {name} - {product['price']:.2f} x {product['quantity']}")


# def main():
#     cart = ShoppingCart()
#     cart.add_product("Apple", 1.5, 4)
#     cart.add_product("Bread", 2.0, 1)
#     cart.add_product("Laptop", 999.99, 1)
#     cart.add_product("Apple", 1.5, 2)     
#     cart.display_cart()
#     print(f"Total: {cart.calculate_total():.2f}")

#     cart.update_quantity("Bread", 3)
#     cart.remove_product("Apple")
#     cart.display_cart()
#     print(f"Total: {cart.calculate_total():.2f}")
#     print("Most expensive:", cart.most_expensive_product())

#     try:
#         cart.remove_product("Milk")
#     except ValueError as error:
#         print("Error:", error)

#     try:
#         cart.add_product("Pen", -1, 2)
#     except ValueError as error:
#         print("Error:", error)

#     cart.empty_cart()
#     cart.display_cart()
#     print("Most expensive:", cart.most_expensive_product())


# if __name__ == "__main__":
#     main()

# --------------------------------------------------------------------------------

# Exercise 5 - Hotel Reservation System

# class Hotel:

#     def __init__(self, name, total_rooms):
#         if not isinstance(name, str) or name.strip() == "":
#             raise ValueError("Hotel name must be a non-empty string.")
#         if isinstance(total_rooms, bool) or not isinstance(total_rooms, int) or total_rooms <= 0:
#             raise ValueError("Total rooms must be a positive whole number.")
#         self.name = name
#         self.total_rooms = total_rooms
#         self.reservations = {}  # room number -> guest name

#     def _check_room(self, room_number):
#         if isinstance(room_number, bool) or not isinstance(room_number, int):
#             raise ValueError("Room number must be a whole number.")
#         if room_number < 1 or room_number > self.total_rooms:
#             raise ValueError(f"Room {room_number} does not exist (rooms 1-{self.total_rooms}).")

#     def book_room(self, room_number, guest_name):
#         self._check_room(room_number)
#         if not isinstance(guest_name, str) or guest_name.strip() == "":
#             raise ValueError("Guest name must be a non-empty string.")
#         if room_number in self.reservations:
#             raise ValueError(f"Room {room_number} is already occupied.")
#         self.reservations[room_number] = guest_name

#     def cancel_reservation(self, room_number):
#         self._check_room(room_number)
#         if room_number not in self.reservations:
#             raise ValueError(f"Room {room_number} has no reservation.")
#         del self.reservations[room_number]

#     def display_available_rooms(self):
#         available = []
#         for room in range(1, self.total_rooms + 1):
#             if room not in self.reservations:
#                 available.append(room)
#         print("Available rooms:", available)

#     def display_occupied_rooms(self):
#         print("Occupied rooms:")
#         if len(self.reservations) == 0:
#             print("  (none)")
#         for room in sorted(self.reservations):
#             print(f"  Room {room}: {self.reservations[room]}")

#     def search_guest(self, guest_name):
#         rooms = []
#         for room in self.reservations:
#             if self.reservations[room].lower() == guest_name.lower():
#                 rooms.append(room)
#         if len(rooms) == 0:
#             print(f"Guest '{guest_name}' not found.")
#         else:
#             print(f"Guest '{guest_name}' is in room(s): {sorted(rooms)}")


# def main():
#     hotel = Hotel("Grand Hotel", 5)

#     hotel.book_room(1, "Anna")
#     hotel.book_room(3, "John")

#     try:
#         hotel.book_room(1, "Mike")
#     except ValueError as error:
#         print("Error:", error)

#     try:
#         hotel.book_room(9, "Mike")
#     except ValueError as error:
#         print("Error:", error)

#     hotel.display_available_rooms()
#     hotel.display_occupied_rooms()
#     hotel.search_guest("John")
#     hotel.search_guest("Mike")

#     hotel.cancel_reservation(1)
#     hotel.display_available_rooms()

#     try:
#         hotel.cancel_reservation(1)
#     except ValueError as error:
#         print("Error:", error)


# if __name__ == "__main__":
#     main()

# --------------------------------------------------------------------------------

# Exercise 7 - Online Store

# class Store:

#     def __init__(self):
#         self.products = {}  

#     def _check_name(self, name):
#         if not isinstance(name, str) or name.strip() == "":
#             raise ValueError("Product name must be a non-empty string.")

#     def _check_count(self, count):
#         if isinstance(count, bool) or not isinstance(count, int) or count <= 0:
#             raise ValueError("Quantity must be a positive whole number.")

#     def add_product(self, name, price, stock):
#         self._check_name(name)
#         if isinstance(price, bool) or not isinstance(price, (int, float)) or price < 0:
#             raise ValueError("Price must be a number that is not negative.")
#         if isinstance(stock, bool) or not isinstance(stock, int) or stock < 0:
#             raise ValueError("Stock must be a whole number that is not negative.")
#         if name in self.products:
#             raise ValueError(f"Product '{name}' already exists.")
#         self.products[name] = {"price": price, "stock": stock}

#     def sell_product(self, name, quantity=1):
#         if name not in self.products:
#             raise ValueError(f"Product '{name}' does not exist.")
#         self._check_count(quantity)
#         if quantity > self.products[name]["stock"]:
#             raise ValueError(f"Not enough '{name}' in stock (available: {self.products[name]['stock']}).")
#         self.products[name]["stock"] -= quantity

#     def restock_product(self, name, quantity):
#         if name not in self.products:
#             raise ValueError(f"Product '{name}' does not exist.")
#         self._check_count(quantity)
#         self.products[name]["stock"] += quantity

#     def search_by_name(self, text):
#         found = False
#         for name in self.products:
#             if text.lower() in name.lower():
#                 product = self.products[name]
#                 print(f"  {name} - {product['price']:.2f} - stock: {product['stock']}")
#                 found = True
#         if not found:
#             print(f"  No product matches '{text}'.")

#     def display_low_stock(self):
#         print("Low stock (less than 5):")
#         found = False
#         for name in self.products:
#             if self.products[name]["stock"] < 5:
#                 print(f"  {name} - stock: {self.products[name]['stock']}")
#                 found = True
#         if not found:
#             print("  (none)")

#     def total_inventory_value(self):
#         total = 0
#         for name in self.products:
#             total += self.products[name]["price"] * self.products[name]["stock"]
#         return total

#     def most_expensive_product(self):
#         best_name = None
#         for name in self.products:
#             if best_name is None or self.products[name]["price"] > self.products[best_name]["price"]:
#                 best_name = name
#         return best_name


# def main():
#     store = Store()
#     store.add_product("Laptop", 1000, 10)
#     store.add_product("Mouse", 25, 3)
#     store.add_product("Keyboard", 50, 4)
#     store.add_product("Monitor", 300, 8)

#     store.sell_product("Laptop", 2)

#     try:
#         store.sell_product("Mouse", 5)
#     except ValueError as error:
#         print("Error:", error)

#     try:
#         store.sell_product("Phone")
#     except ValueError as error:
#         print("Error:", error)

#     store.restock_product("Mouse", 10)

#     print("Search 'key':")
#     store.search_by_name("key")
#     store.display_low_stock()
#     print(f"Total inventory value: {store.total_inventory_value():.2f}")
#     print("Most expensive:", store.most_expensive_product())


# if __name__ == "__main__":
#     main()

# --------------------------------------------------------------------------------

# Exercise 8 - Flight Reservation System

# class Flight:

#     def __init__(self, flight_number, capacity):
#         if not isinstance(flight_number, str) or flight_number.strip() == "":
#             raise ValueError("Flight number must be a non-empty string.")
#         if isinstance(capacity, bool) or not isinstance(capacity, int) or capacity <= 0:
#             raise ValueError("Capacity must be a positive whole number.")
#         self.flight_number = flight_number
#         self.capacity = capacity
#         self.passengers = {}  # passport number -> passenger name

#     def add_passenger(self, name, passport):
#         if not isinstance(name, str) or name.strip() == "":
#             raise ValueError("Name must be a non-empty string.")
#         if not isinstance(passport, str) or passport.strip() == "":
#             raise ValueError("Passport number must be a non-empty string.")
#         if self.is_full():
#             raise ValueError(f"Flight {self.flight_number} is full.")
#         if passport in self.passengers:
#             raise ValueError(f"A passenger with passport {passport} is already on the flight.")
#         self.passengers[passport] = name

#     def remove_passenger(self, passport):
#         if passport not in self.passengers:
#             raise ValueError(f"No passenger with passport {passport}.")
#         del self.passengers[passport]

#     def has_passenger(self, passport):
#         return passport in self.passengers

#     def display_passengers(self):
#         print(f"Passengers on flight {self.flight_number}:")
#         if len(self.passengers) == 0:
#             print("  (none)")
#         for passport in self.passengers:
#             print(f"  {self.passengers[passport]} - {passport}")

#     def count_passengers(self):
#         return len(self.passengers)

#     def is_full(self):
#         return len(self.passengers) >= self.capacity


# def main():
#     flight = Flight("AM101", 3)

#     flight.add_passenger("Anna", "AB123456")
#     flight.add_passenger("John", "CD654321")
#     flight.add_passenger("Maria", "EF111222")

#     print("Full:", flight.is_full())

#     try:
#         flight.add_passenger("Mike", "GH999888")
#     except ValueError as error:
#         print("Error:", error)

#     flight.display_passengers()
#     print("Passengers:", flight.count_passengers())
#     print("Has AB123456:", flight.has_passenger("AB123456"))
#     print("Has ZZ000000:", flight.has_passenger("ZZ000000"))

#     flight.remove_passenger("CD654321")
#     print("Full:", flight.is_full())

#     try:
#         flight.remove_passenger("CD654321")
#     except ValueError as error:
#         print("Error:", error)

#     try:
#         flight.add_passenger("Anna Copy", "AB123456")
#     except ValueError as error:
#         print("Error:", error)

#     flight.display_passengers()


# if __name__ == "__main__":
#     main()

# --------------------------------------------------------------------------------

# Exercise 9 - Employee Database

# class EmployeeDatabase:

#     def __init__(self):
#         self.employees = {} 

#     def hire_employee(self, name, department, salary):
#         if not isinstance(name, str) or name.strip() == "":
#             raise ValueError("Name must be a non-empty string.")
#         if not isinstance(department, str) or department.strip() == "":
#             raise ValueError("Department must be a non-empty string.")
#         if isinstance(salary, bool) or not isinstance(salary, (int, float)) or salary <= 0:
#             raise ValueError("Salary must be a positive number.")
#         if name in self.employees:
#             raise ValueError(f"Employee '{name}' already exists.")
#         self.employees[name] = {"department": department, "salary": salary}

#     def fire_employee(self, name):
#         if name not in self.employees:
#             raise ValueError(f"Employee '{name}' does not exist.")
#         del self.employees[name]

#     def increase_salary(self, name, amount):
#         if name not in self.employees:
#             raise ValueError(f"Employee '{name}' does not exist.")
#         if isinstance(amount, bool) or not isinstance(amount, (int, float)) or amount <= 0:
#             raise ValueError("Increase must be a positive number.")
#         self.employees[name]["salary"] += amount

#     def highest_paid_employee(self):
#         best_name = None
#         for name in self.employees:
#             if best_name is None or self.employees[name]["salary"] > self.employees[best_name]["salary"]:
#                 best_name = name
#         return best_name

#     def average_salary(self):
#         if len(self.employees) == 0:
#             return None
#         total = 0
#         for name in self.employees:
#             total += self.employees[name]["salary"]
#         return total / len(self.employees)

#     def display_by_department(self, department):
#         print(f"Employees in {department}:")
#         found = False
#         for name in self.employees:
#             if self.employees[name]["department"].lower() == department.lower():
#                 print(f"  {name} - {self.employees[name]['salary']}")
#                 found = True
#         if not found:
#             print("  (none)")


# def main():
#     database = EmployeeDatabase()
#     database.hire_employee("Anna", "IT", 3000)
#     database.hire_employee("John", "HR", 2500)
#     database.hire_employee("Maria", "IT", 3500)
#     database.hire_employee("Peter", "Sales", 2800)

#     database.increase_salary("John", 300)
#     database.fire_employee("Peter")

#     try:
#         database.fire_employee("Peter")
#     except ValueError as error:
#         print("Error:", error)

#     try:
#         database.hire_employee("Anna", "IT", 3000)
#     except ValueError as error:
#         print("Error:", error)

#     print("Highest paid:", database.highest_paid_employee())
#     print(f"Average salary: {database.average_salary():.2f}")
#     database.display_by_department("IT")
#     database.display_by_department("Sales")


# if __name__ == "__main__":
#     main()

# --------------------------------------------------------------------------------

# Exercise 10 - School System

# class School:

#     def __init__(self, name):
#         if not isinstance(name, str) or name.strip() == "":
#             raise ValueError("School name must be a non-empty string.")
#         self.name = name
#         self.students = {}  

#     def _check_student(self, student_id):
#         if student_id not in self.students:
#             raise ValueError(f"No student with ID {student_id}.")

#     def add_student(self, name, student_id):
#         if not isinstance(name, str) or name.strip() == "":
#             raise ValueError("Name must be a non-empty string.")
#         if student_id in self.students:
#             raise ValueError(f"A student with ID {student_id} already exists.")
#         self.students[student_id] = {"name": name, "grades": []}

#     def remove_student(self, student_id):
#         self._check_student(student_id)
#         del self.students[student_id]

#     def add_grade(self, student_id, grade):
#         self._check_student(student_id)
#         if isinstance(grade, bool) or not isinstance(grade, (int, float)):
#             raise ValueError("Grade must be a number.")
#         if grade < 0 or grade > 100:
#             raise ValueError("Grade must be between 0 and 100.")
#         self.students[student_id]["grades"].append(grade)

#     def remove_grade(self, student_id, grade):
#         self._check_student(student_id)
#         if grade not in self.students[student_id]["grades"]:
#             raise ValueError(f"Grade {grade} not found for student {student_id}.")
#         self.students[student_id]["grades"].remove(grade)

#     def get_average(self, student_id):
#         self._check_student(student_id)
#         grades = self.students[student_id]["grades"]
#         if len(grades) == 0:
#             return None
#         return sum(grades) / len(grades)

#     def class_average(self):
        
#         total = 0
#         count = 0
#         for student_id in self.students:
#             average = self.get_average(student_id)
#             if average is not None:
#                 total += average
#                 count += 1
#         if count == 0:
#             return None
#         return total / count

#     def best_student(self):
#         best_id = None
#         for student_id in self.students:
#             average = self.get_average(student_id)
#             if average is None:
#                 continue
#             if best_id is None or average > self.get_average(best_id):
#                 best_id = student_id
#         return best_id

#     def worst_student(self):
#         worst_id = None
#         for student_id in self.students:
#             average = self.get_average(student_id)
#             if average is None:
#                 continue
#             if worst_id is None or average < self.get_average(worst_id):
#                 worst_id = student_id
#         return worst_id

#     def display_sorted_by_average(self):
#         with_grades = []
#         without_grades = []
#         for student_id in self.students:
#             if self.get_average(student_id) is None:
#                 without_grades.append(student_id)
#             else:
#                 with_grades.append(student_id)

       
#         for i in range(len(with_grades)):
#             for j in range(len(with_grades) - 1 - i):
#                 if self.get_average(with_grades[j]) < self.get_average(with_grades[j + 1]):
#                     with_grades[j], with_grades[j + 1] = with_grades[j + 1], with_grades[j]

#         print("Students sorted by average:")
#         for student_id in with_grades:
#             print(f"  {self.students[student_id]['name']} (ID {student_id}) - {self.get_average(student_id):.2f}")
#         for student_id in without_grades:
#             print(f"  {self.students[student_id]['name']} (ID {student_id}) - no grades")


# def main():
#     school = School("Central School")
#     school.add_student("Anna", 1)
#     school.add_student("Ben", 2)
#     school.add_student("Clara", 3)
#     school.add_student("David", 4)

#     for grade in (90, 85, 100):
#         school.add_grade(1, grade)
#     for grade in (60, 70):
#         school.add_grade(2, grade)
#     for grade in (75, 80, 95):
#         school.add_grade(3, grade)

#     school.remove_grade(2, 60)

#     try:
#         school.add_grade(99, 80)
#     except ValueError as error:
#         print("Error:", error)

#     try:
#         school.add_student("Anna Copy", 1)
#     except ValueError as error:
#         print("Error:", error)

#     print(f"Class average: {school.class_average():.2f}")

#     best_id = school.best_student()
#     worst_id = school.worst_student()
#     print("Best student:", school.students[best_id]["name"])
#     print("Worst student:", school.students[worst_id]["name"])

#     school.display_sorted_by_average()

#     school.remove_student(4)
#     school.display_sorted_by_average()


# if __name__ == "__main__":
#     main()

# --------------------------------------------------------------------------------

# Exercise 11 - Inventory Management

# class Inventory:

#     def __init__(self):
#         self.items = {} 

#     def _check_quantity(self, quantity):
#         if isinstance(quantity, bool) or not isinstance(quantity, int) or quantity < 0:
#             raise ValueError("Quantity must be a whole number that is not negative.")

#     def add_item(self, name, price, quantity):
#         if not isinstance(name, str) or name.strip() == "":
#             raise ValueError("Item name must be a non-empty string.")
#         if isinstance(price, bool) or not isinstance(price, (int, float)) or price < 0:
#             raise ValueError("Price must be a number that is not negative.")
#         self._check_quantity(quantity)
#         if name in self.items:
#             raise ValueError(f"Item '{name}' already exists.")
#         self.items[name] = {"price": price, "quantity": quantity}

#     def remove_item(self, name):
#         if name not in self.items:
#             raise ValueError(f"Item '{name}' does not exist.")
#         del self.items[name]

#     def update_quantity(self, name, quantity):
#         if name not in self.items:
#             raise ValueError(f"Item '{name}' does not exist.")
#         self._check_quantity(quantity)
#         self.items[name]["quantity"] = quantity

#     def search_item(self, text):
#         found = False
#         for name in self.items:
#             if text.lower() in name.lower():
#                 item = self.items[name]
#                 print(f"  {name} - {item['price']:.2f} - quantity: {item['quantity']}")
#                 found = True
#         if not found:
#             print(f"  No item matches '{text}'.")

#     def display_sorted_by_price(self):
#         names = list(self.items)
        
#         for i in range(len(names)):
#             for j in range(len(names) - 1 - i):
#                 if self.items[names[j]]["price"] > self.items[names[j + 1]]["price"]:
#                     names[j], names[j + 1] = names[j + 1], names[j]
#         print("Items sorted by price:")
#         for name in names:
#             print(f"  {name} - {self.items[name]['price']:.2f}")

#     def total_value(self):
#         total = 0
#         for name in self.items:
#             total += self.items[name]["price"] * self.items[name]["quantity"]
#         return total

#     def display_out_of_stock(self):
#         print("Out of stock:")
#         found = False
#         for name in self.items:
#             if self.items[name]["quantity"] == 0:
#                 print(f"  {name}")
#                 found = True
#         if not found:
#             print("  (none)")


# def main():
#     inventory = Inventory()
#     inventory.add_item("Notebook", 3.5, 100)
#     inventory.add_item("Pen", 1.2, 0)
#     inventory.add_item("Backpack", 45, 10)
#     inventory.add_item("Stapler", 8, 0)

#     try:
#         inventory.add_item("Pen", 1.0, 5)
#     except ValueError as error:
#         print("Error:", error)

#     inventory.update_quantity("Notebook", 80)
#     inventory.remove_item("Stapler")

#     try:
#         inventory.remove_item("Stapler")
#     except ValueError as error:
#         print("Error:", error)

#     print("Search 'pack':")
#     inventory.search_item("pack")
#     inventory.display_sorted_by_price()
#     print(f"Total value: {inventory.total_value():.2f}")
#     inventory.display_out_of_stock()


# if __name__ == "__main__":
#     main()


# --------------------------------------------------------------------------------

# Exercise 12 - Car Rental System

# class CarRental:

#     def __init__(self):
#         self.cars = {}      
#         self.next_id = 1

#     def _check_car(self, car_id):
#         if car_id not in self.cars:
#             raise ValueError(f"No car with ID {car_id}.")

#     def _car_text(self, car_id):
#         car = self.cars[car_id]
#         return f"[{car_id}] {car['year']} {car['brand']} {car['model']} - {car['price_per_day']:.2f} per day"

#     def add_car(self, brand, model, year, price_per_day):
#         if not isinstance(brand, str) or brand.strip() == "":
#             raise ValueError("Brand must be a non-empty string.")
#         if not isinstance(model, str) or model.strip() == "":
#             raise ValueError("Model must be a non-empty string.")
#         if isinstance(year, bool) or not isinstance(year, int) or year < 1900:
#             raise ValueError("Year must be a valid whole number.")
#         if isinstance(price_per_day, bool) or not isinstance(price_per_day, (int, float)) or price_per_day <= 0:
#             raise ValueError("Price per day must be a positive number.")
#         car_id = self.next_id
#         self.next_id += 1
#         self.cars[car_id] = {
#             "brand": brand,
#             "model": model,
#             "year": year,
#             "price_per_day": price_per_day,
#             "available": True,
#         }
#         return car_id

#     def rent_car(self, car_id):
#         self._check_car(car_id)
#         if not self.cars[car_id]["available"]:
#             raise ValueError(f"Car {car_id} is already rented.")
#         self.cars[car_id]["available"] = False

#     def return_car(self, car_id):
#         self._check_car(car_id)
#         if self.cars[car_id]["available"]:
#             raise ValueError(f"Car {car_id} was not rented.")
#         self.cars[car_id]["available"] = True

#     def search_by_brand(self, brand):
#         found = False
#         for car_id in self.cars:
#             if self.cars[car_id]["brand"].lower() == brand.lower():
#                 status = "available" if self.cars[car_id]["available"] else "rented"
#                 print(f"  {self._car_text(car_id)} ({status})")
#                 found = True
#         if not found:
#             print(f"  No cars of brand '{brand}'.")

#     def display_available_cars(self):
#         print("Available cars:")
#         found = False
#         for car_id in self.cars:
#             if self.cars[car_id]["available"]:
#                 print(f"  {self._car_text(car_id)}")
#                 found = True
#         if not found:
#             print("  (none)")

#     def calculate_rental_cost(self, car_id, days):
#         self._check_car(car_id)
#         if isinstance(days, bool) or not isinstance(days, int) or days <= 0:
#             raise ValueError("Days must be a positive whole number.")
#         return self.cars[car_id]["price_per_day"] * days

#     def display_rented_cars(self):
#         print("Rented cars:")
#         found = False
#         for car_id in self.cars:
#             if not self.cars[car_id]["available"]:
#                 print(f"  {self._car_text(car_id)}")
#                 found = True
#         if not found:
#             print("  (none)")


# def main():
#     rental = CarRental()
#     toyota = rental.add_car("Toyota", "Corolla", 2020, 40)
#     bmw = rental.add_car("BMW", "X5", 2022, 120)
#     rental.add_car("Toyota", "Camry", 2019, 50)

#     rental.rent_car(bmw)

#     try:
#         rental.rent_car(bmw)
#     except ValueError as error:
#         print("Error:", error)

#     try:
#         rental.return_car(toyota)
#     except ValueError as error:
#         print("Error:", error)

#     try:
#         rental.rent_car(99)
#     except ValueError as error:
#         print("Error:", error)

#     rental.display_available_cars()
#     rental.display_rented_cars()

#     print("Toyota cars:")
#     rental.search_by_brand("Toyota")

#     print(f"Cost of car {bmw} for 3 days: {rental.calculate_rental_cost(bmw, 3):.2f}")

#     rental.return_car(bmw)
#     rental.display_rented_cars()


# if __name__ == "__main__":
#     main()


# --------------------------------END------------------------------------------------