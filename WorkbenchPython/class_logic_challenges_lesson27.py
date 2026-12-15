#The doctors and the scientists are found out that you can learn about your illness coronavirus from home by the following formula. If you duplicate your body temperature by Celsus with the number of pi(math) and round up to the nearest whole number and if it is between the intervals of 120 to 128 so you have coronavirus otherwise no. Task: Create a class that accepts a number of your body temperature by Celsius and duplicate with the number of pi and rounded up to the nearest whole number
# import math

# class Coronavirus:

#     lower_limit = 120
#     upper_limit = 128

#     def __init__(self, temperature_celsius):
#         self.temperature_celsius = temperature_celsius

#     def celsius_result(self):
#         return math.ceil(self.temperature_celsius * math.pi)

#     def check_status(self):
#         result = self.celsius_result()
#         if self.lower_limit <= result <= self.upper_limit:
#             return "You have coronavirus"
#         return "Everything is ok"

# for temperature in [36.6, 38, 40, 40.74, 40.75]:
#     check = Coronavirus(temperature)
#     print(f"The temperature is {temperature} Celsius. {check.check_status()}")
    


#--------------------------------------------------------------------------------

#Find your name number (3 point) Difficulty: Medium The english scientists found out that each english letter has its corresponding numbers. And they create a chart where: 1 = a, j, s 2 = b, k, t 3 = c, l, u 4 = d, m, v 5 = e, n, w 6 = f, o, x 7 = g, p, y 8 = h, q, z 9 = i, r and you will know if your name is widespread or no when you square root your name number and arranging number in ascending order is less than 5: Task: Create a class that accepts a string of your name and it will tell the number of your name will tell if it is widespread or not .
# import math

# class NameNumberChecker:

#     LETTERS_GROUP = {
#         1: "ajs",
#         2: "bkt",
#         3: "clu",
#         4: "dmv",
#         5: "enw",
#         6: "fox",
#         7: "gpy",
#         8: "hqz",
#         9: "ir",
#     }

#     def __init__(self, name):
#         self.name = name
#         self._letter_to_number = self._build_letter_map()

#     def _build_letter_map(self):
#         mapping = {}
#         for number, letters in self.LETTERS_GROUP.items():
#             for letter in letters:
#                 mapping[letter] = number
#         return mapping

#     def calculate_name_number(self):
#         lowercase_name = self.name.lower()
#         total = 0
#         for character in lowercase_name:
#             if character in self._letter_to_number:
#                 total += self._letter_to_number[character]
#         return total

#     def get_result(self):
#         name_number = self.calculate_name_number()
#         status = "Yes" if math.sqrt(name_number) < 5 else "No"
#         return f"{name_number}, {status}"

# for name in ["Anna", "Ani", "Michael", "Jon", "Shakira", "Kim", "Jeffrey Epstein"]:
#     checker = NameNumberChecker(name)
#     print(f"{name} -> {checker.get_result()}")

#--------------------------------------------------------------------------------

#Harry Potter (5 point) Difficulty: Hard You are Harry Potter and you fight with Lord Voldemort in order to protect your friends. You should use magic words for winning him. You both use the following magic words during fighting: Avada Kedavra, Crucio, Imperio . You get 1 point when your word corresponds to his, otherwise you lose 1 point. You have three attempts and you will become a winner if you have 2 corresponding words. Task: Create a class that accepts three string through which you will try to guess the random magic word of the Lord Voldemort. Input Format: Three strings which you will use for fighting. Output Format: It will return the Lord Voldemort’s three random magic words. And if you have 2 and more corresponding words it will say ‘’You win’’ otherwise it will say ‘’You lose’’. Sample Input: Avada Kedavra Crucio Imperio Sample Output: Imperio Crucio Imperio You win Explanation: You become a winner as you had 2 corresponding and you got 1 point. At first you lose 1 point, then you got 1 point and afterwards you again got 1 point 0 - 1 + 1 + 1 = 1

# import random

# class HarryPotterDuel:

#     MAGIC_WORDS = ["Avada Kedavra", "Crucio", "Imperio"]
#     ROUNDS = 3
#     WINNING_WORDS = 2

#     def __init__(self, word1, word2, word3):
#         self.harry_words = [word1, word2, word3]
#         self.voldemort_words = [random.choice(self.MAGIC_WORDS) for _ in range(self.ROUNDS)]

#     def calculate_score(self):
#         score = 0
#         matches = 0
#         for harry_word, voldemort_word in zip(self.harry_words, self.voldemort_words):
#             if harry_word == voldemort_word:
#                 score += 1
#                 matches += 1
#             else:
#                 score -= 1
#         return score, matches

#     def get_result(self):
#         _, matches = self.calculate_score()
#         outcome = "You Win" if matches >= self.WINNING_WORDS else "You Lose"
#         voldemort_line = " ".join(self.voldemort_words)
#         return f"{voldemort_line}\n{outcome}"

# duel = HarryPotterDuel("Avada Kedavra", "Crucio", "Imperio")
# print(duel.get_result())

#--------------------------------------------------------------------------------

# class TriangleChecker:

#     def __init__(self, a, b, c):
#         self.a = a
#         self.b = b
#         self.c = c

#     def is_triangle(self):
#         sides = [self.a, self.b, self.c]

#         for side in sides:
#             if not isinstance(side, (int, float)) or isinstance(side, bool):
#                 return "You need to enter numbers only!"

#         for side in sides:
#             if side < 0:
#                 return "It won't work with negative numbers!"

#         a, b, c = sides
#         if a + b > c and a + c > b and b + c > a:
#             return "Hooray, a triangle can be built!"

#         return "Unfortunately, a triangle cannot be made from this."

# checker = TriangleChecker(3, 4, 5)
# print(checker.is_triangle())