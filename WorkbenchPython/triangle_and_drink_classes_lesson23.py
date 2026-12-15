# class CarbonatedDrinks:

#     def __init__(self, taste="No Taste"):
#         self.taste = taste

#     def show_taste(self):
#         if self.taste == "No Taste":
#             print("It's a Mineral Water!")
#         else: 
#             print(f"It's a {self.taste} Drink!")

# drink_1 = CarbonatedDrinks("Apple")
# drink_2 = CarbonatedDrinks("Banana")
# drink_3 = CarbonatedDrinks()

# drink_1.show_taste()
# drink_2.show_taste()
# drink_3.show_taste()


# class Triangle:
#     def __init__(self, a, b, c):
#         self.a = a
#         self.b = b
#         self.c = c
#         self.perimeter = a + b + c

#         s = self.perimeter / 2
#         self.area = (s * (s - a) * (s - b) * (s - c)) ** 0.5

#         self.is_right = self.is_right_triangle()

#     def is_right_triangle(self):
#         a, b, c = self.a, self.b, self.c
#         return round(a ** 2 + b ** 2 - c ** 2) == 0

#     def status(self):
#         print(f"The perimeter of the triangle is {self.perimeter}")
#         print(f"The area of the triangle is {self.area}")
#         if self.is_right:
#             print("It's a right triangle")
#         else:
#             print("It's not a right triangle")

    

# Triangle_1 = Triangle(6, 4, 5)
# Triangle_1.status()

# trangle_2 = Triangle(3, 4, 5)
# trangle_2.status()