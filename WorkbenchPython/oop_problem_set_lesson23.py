#Introduction to OOP 1. The Fight Task Description You are part of a mobile game development team, and you have been assigned the following section of the client's specifications: There are two units, both named "Warrior." Each starts with 100 health points. They strike each other in random order. The attacker does not lose health. The unit being hit loses 20 health points per strike. After each strike, a message must be displayed indicating which unit attacked and how much health the opponent has left. As soon as a unit's health runs out, the program terminates with a message announcing the winner. Implement this program. Evaluation Criteria ● The calculation results are correct. ● The models are implemented using an OOP approach; core functionality is defined within class methods and separate functions. ● Messages regarding the process are meaningful and clear to the user. ● Variables, functions, and custom class methods have meaningful names (e.g., not a, b, c, d).

# import random

# class Warrior:

#     strike_damage = 20
#     starting_health = 100

#     def __init__(self, name: str):
#         self.name = name
#         self.health = self.starting_health

#     def is_alive(self) -> bool:
#         return self.health > 0
    
#     def receive_strike(self, damage: int) -> None:
#         self.health = max(self.health - damage, 0)

#     def attack(self, opponent: "Warrior") -> None:
#         opponent.receive_strike(self.strike_damage)
#         print(f"{self.name} attacks! {opponent.name} has"
#               f" {opponent.health} health points remaining."
#               )

# class Battle:

#     def __init__(self, first_warrior: Warrior, second_warrior: Warrior):
#         self.first_warrior = first_warrior
#         self.second_warrior = second_warrior


#     def _choose_attacker_and_defender(self):

#         if random.choice([True, False]):
#             return self.first_warrior, self.second_warrior
#         return self.second_warrior, self.first_warrior

#     def run(self) -> None:
#         print("The battle begins!\n")

#         while self.first_warrior.is_alive() and self.second_warrior.is_alive():
#             attacker, defender = self._choose_attacker_and_defender()
#             attacker.attack(defender)

#             if not defender.is_alive():
#                 self._announce_winner(winner=attacker, loser=defender)
#                 break

#     @staticmethod

#     def _announce_winner(winner: Warrior, loser: Warrior) -> None:
#         print(f"\n{loser.name} has fallen! {winner.name} wins the battle!")


# def main():
#     warrior_one = Warrior("Warrior")
#     warrior_two = Warrior("Warrior")

#     battle = Battle(warrior_one, warrior_two)
#     battle.run()

# if __name__ == "__main__":
#     main()


#Introduction to OOP 2. Students Task Implement a model named `Student` containing the following fields: "Full Name," "Group Number," and "Academic Performance" (a list of five elements). Then, create a list of ten students (you may invent the data or prompt the user for it) and sort the list in ascending order based on the average grade. Display the result on the screen. Evaluation Criteria ● The calculation results are correct. ● Input prompts are clear and appropriate. ● The models are implemented using an OOP style; core functionality is defined within class methods and separate functions. ● Messages regarding the process are meaningful and user-friendly. ● Variables, functions, and custom class methods have meaningful names (e.g., not `a`, `b`, `c`, `d`).


# from typing import List


# class Student:
    

#     GRADE_COUNT = 5

#     def __init__(self, full_name: str, group_number: str, academic_performance: List[float]):
#         if len(academic_performance) != self.GRADE_COUNT:
#             raise ValueError(
#                 f"Academic performance must contain exactly {self.GRADE_COUNT} grades."
#             )
#         self.full_name = full_name
#         self.group_number = group_number
#         self.academic_performance = academic_performance

#     def calculate_average_grade(self) -> float:
        
#         return sum(self.academic_performance) / len(self.academic_performance)

#     def describe(self) -> str:
        
#         average_grade = self.calculate_average_grade()
#         grades_text = ", ".join(str(grade) for grade in self.academic_performance)
#         return (
#             f"{self.full_name} (Group {self.group_number}) - "
#             f"Grades: [{grades_text}] - Average: {average_grade:.2f}"
#         )


# class StudentRoster:
    

#     def __init__(self, students: List[Student]):
#         self.students = students

#     def sorted_by_average_grade(self, ascending: bool = True) -> List[Student]:
        
#         return sorted(
#             self.students,
#             key=lambda student: student.calculate_average_grade(),
#             reverse=not ascending,
#         )

#     def display(self, students: List[Student] = None) -> None:
        
#         students_to_display = students if students is not None else self.students
#         for position, student in enumerate(students_to_display, start=1):
#             print(f"{position}. {student.describe()}")


# def build_sample_students() -> List[Student]:
    
#     sample_data = [
#         ("Alice Johnson", "G-101", [88, 92, 79, 85, 90]),
#         ("Brian Kim", "G-101", [65, 70, 72, 68, 75]),
#         ("Carla Mendes", "G-102", [95, 91, 89, 93, 97]),
#         ("David Osei", "G-102", [55, 60, 58, 62, 50]),
#         ("Elena Petrova", "G-103", [80, 82, 78, 84, 81]),
#         ("Farid Hassan", "G-103", [72, 74, 70, 69, 73]),
#         ("Grace Liu", "G-104", [99, 98, 100, 97, 96]),
#         ("Hiroshi Tanaka", "G-104", [60, 65, 63, 61, 64]),
#         ("Isabella Rossi", "G-105", [85, 87, 83, 88, 86]),
#         ("Jamal Carter", "G-105", [77, 75, 79, 76, 78]),
#     ]
#     return [
#         Student(full_name, group_number, academic_performance)
#         for full_name, group_number, academic_performance in sample_data
#     ]


# def main():
#     students = build_sample_students()
#     roster = StudentRoster(students)

#     print("All students (unsorted):\n")
#     roster.display()

#     print("\nStudents sorted by average grade (ascending):\n")
#     ascending_order = roster.sorted_by_average_grade(ascending=True)
#     roster.display(ascending_order)


# if __name__ == "__main__":
#     main()


#Introduction to OOP 3. Circle Task Description Circles are drawn on a coordinate plane; each circle is defined by the following parameters: the X and Y coordinates of its center and the value R (the radius). By default, the center is at (0, 0) and the radius is 1. Implement a "Circle" class that is initialized using these parameters. The circle must also be able to: 1. Calculate and return its area. 2. Calculate and return its perimeter (circumference). 3. Increase in size by a factor of K. 4. Determine whether it intersects with another circle. Evaluation Criteria ● Calculation results are correct. ● Models are implemented using an OOP style; core functionality is defined within class methods and separate functions. ● Variables, functions, and custom class methods have meaningful names (e.g., not a, b, c, d).

# import math


# class Circle:
    

#     def __init__(self, center_x: float = 0, center_y: float = 0, radius: float = 1):
#         if radius <= 0:
#             raise ValueError("Radius must be a positive number.")
#         self.center_x = center_x
#         self.center_y = center_y
#         self.radius = radius

#     def calculate_area(self) -> float:
        
#         return math.pi * self.radius ** 2

#     def calculate_perimeter(self) -> float:
        
#         return 2 * math.pi * self.radius

#     def scale(self, scale_factor: float) -> None:
        
#         if scale_factor <= 0:
#             raise ValueError("Scale factor must be a positive number.")
#         self.radius *= scale_factor

#     def distance_to(self, other_circle: "Circle") -> float:
        
#         return math.hypot(
#             self.center_x - other_circle.center_x,
#             self.center_y - other_circle.center_y,
#         )

#     def intersects(self, other_circle: "Circle") -> bool:
        
#         distance_between_centers = self.distance_to(other_circle)
#         sum_of_radii = self.radius + other_circle.radius
#         difference_of_radii = abs(self.radius - other_circle.radius)
#         return difference_of_radii <= distance_between_centers <= sum_of_radii

#     def describe(self) -> str:
        
#         return (
#             f"Circle(center=({self.center_x}, {self.center_y}), "
#             f"radius={self.radius:.2f})"
#         )


# def demonstrate_circle_calculations(circle: Circle) -> None:
    
#     print(f"{circle.describe()}")
#     print(f"  Area: {circle.calculate_area():.2f}")
#     print(f"  Perimeter: {circle.calculate_perimeter():.2f}")


# def demonstrate_scaling(circle: Circle, scale_factor: float) -> None:
    
#     original_description = circle.describe()
#     circle.scale(scale_factor)
#     print(
#         f"Scaling {original_description} by a factor of {scale_factor} "
#         f"gives {circle.describe()}"
#     )


# def demonstrate_intersection(first_circle: Circle, second_circle: Circle) -> None:
    
#     if first_circle.intersects(second_circle):
#         print(f"{first_circle.describe()} intersects {second_circle.describe()}.")
#     else:
#         print(f"{first_circle.describe()} does NOT intersect {second_circle.describe()}.")


# def main():
#     default_circle = Circle()
#     custom_circle = Circle(center_x=3, center_y=4, radius=2)

#     print("Area and perimeter calculations:\n")
#     demonstrate_circle_calculations(default_circle)
#     demonstrate_circle_calculations(custom_circle)

#     print("\nScaling demonstration:\n")
#     demonstrate_scaling(Circle(radius=2), scale_factor=1.5)

#     print("\nIntersection checks:\n")
#     circle_a = Circle(center_x=0, center_y=0, radius=5)
#     circle_b = Circle(center_x=6, center_y=0, radius=3)
#     circle_c = Circle(center_x=20, center_y=20, radius=1)

#     demonstrate_intersection(circle_a, circle_b)
#     demonstrate_intersection(circle_a, circle_c)


# if __name__ == "__main__":
#     main()

# """
# Parents and Children - an OOP model of a parent who can care for children.

# A Parent has:
# - A name
# - An age
# - A list of children

# A Parent can:
# 1. Provide information about themselves.
# 2. Calm a child down.
# 3. Feed a child.

# A Child has:
# - A name
# - An age (must be at least 16 years younger than their parent)
# - A calmness state (a numeric level from 0 = distressed to 100 = perfectly calm)
# - A hunger state (a numeric level from 0 = full to 100 = starving)
# """

# MINIMUM_PARENT_CHILD_AGE_GAP = 16

# MAX_STATE_LEVEL = 100
# MIN_STATE_LEVEL = 0

# CALMING_EFFECT = 30
# FEEDING_EFFECT = 40

# CALM_THRESHOLD = 70
# FED_THRESHOLD = 30


# class Child:
    

#     def __init__(self, name: str, age: int):
#         self.name = name
#         self.age = age
#         self.calmness_level = MAX_STATE_LEVEL
#         self.hunger_level = MIN_STATE_LEVEL

#     def describe_state(self) -> str:
        
#         mood = "calm" if self.calmness_level >= CALM_THRESHOLD else "upset"
#         appetite = "full" if self.hunger_level <= FED_THRESHOLD else "hungry"
#         return (
#             f"{self.name} (age {self.age}) is currently {mood} "
#             f"(calmness: {self.calmness_level}) and {appetite} "
#             f"(hunger: {self.hunger_level})."
#         )

#     def become_upset(self, amount: int = 20) -> None:
        
#         self.calmness_level = max(MIN_STATE_LEVEL, self.calmness_level - amount)

#     def become_hungry(self, amount: int = 20) -> None:
        
#         self.hunger_level = min(MAX_STATE_LEVEL, self.hunger_level + amount)

#     def receive_calming(self, amount: int) -> None:
        
#         self.calmness_level = min(MAX_STATE_LEVEL, self.calmness_level + amount)

#     def receive_food(self, amount: int) -> None:
        
#         self.hunger_level = max(MIN_STATE_LEVEL, self.hunger_level - amount)


# class Parent:
    

#     def __init__(self, name: str, age: int):
#         self.name = name
#         self.age = age
#         self.children = []

#     def add_child(self, child: Child) -> None:
        
#         age_gap = self.age - child.age
#         if age_gap < MINIMUM_PARENT_CHILD_AGE_GAP:
#             raise ValueError(
#                 f"{child.name} must be at least {MINIMUM_PARENT_CHILD_AGE_GAP} "
#                 f"years younger than {self.name}, but the age gap is only {age_gap}."
#             )
#         self.children.append(child)

#     def introduce_self(self) -> str:
        
#         if self.children:
#             children_names = ", ".join(child.name for child in self.children)
#         else:
#             children_names = "no children yet"
#         return f"Hi, I'm {self.name}, {self.age} years old, and my children are: {children_names}."

#     def calm_child(self, child: Child) -> None:
        
#         child.receive_calming(CALMING_EFFECT)
#         print(f"{self.name} calms {child.name} down. {child.describe_state()}")

#     def feed_child(self, child: Child) -> None:
        
#         child.receive_food(FEEDING_EFFECT)
#         print(f"{self.name} feeds {child.name}. {child.describe_state()}")


# def demonstrate_parenting(parent: Parent) -> None:
    
#     print(parent.introduce_self())
#     print()

#     for child in parent.children:
#         child.become_upset(amount=50)
#         child.become_hungry(amount=60)
#         print(f"Before care: {child.describe_state()}")

#         parent.calm_child(child)
#         parent.feed_child(child)
#         print()


# def main():
#     jane = Parent(name="Jane", age=40)

#     liam = Child(name="Liam", age=10)
#     mia = Child(name="Mia", age=6)

#     jane.add_child(liam)
#     jane.add_child(mia)

#     demonstrate_parenting(jane)

#     try:
#         jane.add_child(Child(name="Noah", age=28))
#     except ValueError as error:
#         print(f"Could not add child: {error}")


# if __name__ == "__main__":
#     main()


# """
# Happy Farm 2 - adds a Gardener who tends a potato bed and harvests the crop.

# Classes:
# - Potato: has a position in the bed and a maturity stage (0-3, where 3 is
#   fully ripe). It can report its maturity and grow one stage at a time.
# - PotatoBed: holds a list of potatoes. It can grow every potato in the bed
#   and report the maturity of all of them.
# - Gardener: has a name and a garden bed to tend. Can tend the bed (make
#   everything grow) and harvest the crop (collect every fully ripe potato).
# """

# from typing import List, Optional

# MATURITY_STAGE_NAMES = ["Seedling", "Sprout", "Budding", "Ripe"]
# MAX_MATURITY_STAGE = len(MATURITY_STAGE_NAMES) - 1  


# class Potato:
    

#     def __init__(self, position_in_bed: int):
#         self.position_in_bed = position_in_bed
#         self.maturity_stage = 0

#     def describe_maturity(self) -> str:
        
#         stage_name = MATURITY_STAGE_NAMES[self.maturity_stage]
#         return f"Potato #{self.position_in_bed}: {stage_name} (stage {self.maturity_stage}/{MAX_MATURITY_STAGE})"

#     def grow(self) -> None:
        
#         if self.maturity_stage < MAX_MATURITY_STAGE:
#             self.maturity_stage += 1

#     def is_ripe(self) -> bool:
        
#         return self.maturity_stage == MAX_MATURITY_STAGE


# class PotatoBed:
    

#     def __init__(self, potato_count: int):
#         self.potatoes: List[Potato] = [
#             Potato(position_in_bed=position)
#             for position in range(1, potato_count + 1)
#         ]

#     def grow_all_potatoes(self) -> None:
       
#         for potato in self.potatoes:
#             potato.grow()

#     def describe_maturity(self) -> str:
        
#         lines = [potato.describe_maturity() for potato in self.potatoes]
#         return "\n".join(lines)

#     def collect_ripe_potatoes(self) -> List[Potato]:
        
#         ripe_potatoes = [potato for potato in self.potatoes if potato.is_ripe()]
#         for potato in ripe_potatoes:
#             self.potatoes.remove(potato)
#         return ripe_potatoes


# class Gardener:
    

#     def __init__(self, name: str, garden_bed: PotatoBed):
#         self.name = name
#         self.garden_bed = garden_bed
#         self.harvested_potatoes: List[Potato] = []

#     def tend_garden_bed(self) -> None:
        
#         self.garden_bed.grow_all_potatoes()
#         print(f"{self.name} tends to the garden bed:")
#         print(self.garden_bed.describe_maturity())

#     def harvest_crop(self) -> None:
        
#         newly_harvested = self.garden_bed.collect_ripe_potatoes()
#         self.harvested_potatoes.extend(newly_harvested)

#         if newly_harvested:
#             print(
#                 f"{self.name} harvests {len(newly_harvested)} ripe potato(es). "
#                 f"Total harvested so far: {len(self.harvested_potatoes)}."
#             )
#         else:
#             print(f"{self.name} checks the bed, but no potatoes are ripe yet.")


# def main():
#     potato_bed = PotatoBed(potato_count=5)
#     gardener = Gardener(name="Farmer Joe", garden_bed=potato_bed)

#     print("Starting maturity of the bed:")
#     print(potato_bed.describe_maturity())
#     print()

#     for day in range(1, 4):
#         print(f"--- Day {day} ---")
#         gardener.tend_garden_bed()
#         gardener.harvest_crop()
#         print()

#     print(f"Final total potatoes harvested by {gardener.name}: {len(gardener.harvested_potatoes)}")


# if __name__ == "__main__":
#     main()


# """
# Magic - combining elements to create new ones.

# Four basic elements: Water, Air, Fire, Earth.
# Combining two of them (via the `+` operator, using __add__) yields a new
# element according to this table:

#     Water + Air    = Storm
#     Water + Fire   = Steam
#     Water + Earth  = Mud
#     Air   + Fire   = Lightning
#     Air   + Earth  = Dust
#     Fire  + Earth  = Lava

# If a combination is not defined, the result is None.

# Bonus: an extra element, Obsidian, is created by combining Lava with Water.
# """

# from typing import Optional, Type


# class Element:
    

#     name = "Element"

#     def __add__(self, other: "Element") -> Optional["Element"]:
        
#         return combine_elements(self, other)

#     def __repr__(self) -> str:
#         return self.name


# # --- Basic elements -------------------------------------------------------

# class Water(Element):
#     name = "Water"


# class Air(Element):
#     name = "Air"


# class Fire(Element):
#     name = "Fire"


# class Earth(Element):
#     name = "Earth"


# # --- Elements created by combining two basic elements ----------------------

# class Storm(Element):
#     name = "Storm"


# class Steam(Element):
#     name = "Steam"


# class Mud(Element):
#     name = "Mud"


# class Lightning(Element):
#     name = "Lightning"


# class Dust(Element):
#     name = "Dust"


# class Lava(Element):
#     name = "Lava"


# # a custom element and its own combination ------------------------

# class Obsidian(Element):
#     """A bonus element: formed when scalding Lava meets Water and hardens."""
#     name = "Obsidian"


# # --- Transformation table ---------------------------------------------------

# ELEMENT_COMBINATIONS = {
#     frozenset({Water, Air}): Storm,
#     frozenset({Water, Fire}): Steam,
#     frozenset({Water, Earth}): Mud,
#     frozenset({Air, Fire}): Lightning,
#     frozenset({Air, Earth}): Dust,
#     frozenset({Fire, Earth}): Lava,
#     frozenset({Lava, Water}): Obsidian,  
# }


# def combine_elements(first_element: Element, second_element: Element) -> Optional[Element]:
    
#     combination_key = frozenset({type(first_element), type(second_element)})
#     result_class: Optional[Type[Element]] = ELEMENT_COMBINATIONS.get(combination_key)
#     if result_class is None:
#         return None
#     return result_class()


# def demonstrate_combination(first_element: Element, second_element: Element) -> None:
    
#     result = first_element + second_element
#     if result is None:
#         print(f"{first_element} + {second_element} = undefined (no such element)")
#     else:
#         print(f"{first_element} + {second_element} = {result}")


# def main():
#     water, air, fire, earth = Water(), Air(), Fire(), Earth()

#     print("Basic element combinations:\n")
#     demonstrate_combination(water, air)
#     demonstrate_combination(water, fire)
#     demonstrate_combination(water, earth)
#     demonstrate_combination(air, fire)
#     demonstrate_combination(air, earth)
#     demonstrate_combination(fire, earth)

#     print("\nUndefined combinations:\n")
#     demonstrate_combination(water, water)
#     demonstrate_combination(fire, fire)

#     print("\nBonus combination (custom element):\n")
#     lava = fire + earth
#     demonstrate_combination(lava, water)


# if __name__ == "__main__":
#     main()

# """
# Living Together - a simulation of two people sharing a house for 365 days.

# A Person can:
# 1. Eat       (+ satiety, - food from the house)
# 2. Work      (- satiety, + money to the house)
# 3. Play      (- satiety)
# 4. Go shopping for food (+ food to the house, - money from the house)

# A Person has a name, a satiety level (starts at 50), and lives in a House.
# A House has a fridge (starts with 50 units of food) and a nightstand
# (starts with 0 money), both shared between everyone living there.

# If a person's satiety drops below zero, they die.

# Each day, a person's action is decided by:
# 1. Roll a die (1-6).
# 2. If satiety < 20            -> eat.
# 3. Else if house food < 10    -> go shopping.
# 4. Else if house money < 50   -> work.
# 5. Else if the die roll is 1  -> work.
# 6. Else if the die roll is 2  -> eat.
# 7. Otherwise                  -> play.
# """

# import random
# from typing import List

# SIMULATION_DAYS = 365

# STARTING_SATIETY = 50
# STARTING_HOUSE_FOOD = 50
# STARTING_HOUSE_MONEY = 0

# EAT_SATIETY_GAIN = 15
# EAT_FOOD_COST = 10

# WORK_SATIETY_COST = 10
# WORK_MONEY_GAIN = 25

# PLAY_SATIETY_COST = 5

# SHOPPING_TRIP_FOOD_GAIN = 30
# SHOPPING_TRIP_COST = 20

# LOW_SATIETY_THRESHOLD = 20
# LOW_FOOD_THRESHOLD = 10
# LOW_MONEY_THRESHOLD = 50


# class House:
    

#     def __init__(self):
#         self.food = STARTING_HOUSE_FOOD
#         self.money = STARTING_HOUSE_MONEY

#     def has_enough_food(self, amount: int) -> bool:
        
#         return self.food >= amount

#     def has_enough_money(self, amount: int) -> bool:
        
#         return self.money >= amount

#     def consume_food(self, amount: int) -> None:
        
#         self.food = max(0, self.food - amount)

#     def add_food(self, amount: int) -> None:
        
#         self.food += amount

#     def add_money(self, amount: int) -> None:
        
#         self.money += amount

#     def spend_money(self, amount: int) -> None:
        
#         self.money = max(0, self.money - amount)


# class Person:
    

#     def __init__(self, name: str, house: House):
#         self.name = name
#         self.house = house
#         self.satiety = STARTING_SATIETY
#         self.is_alive = True

#     def eat(self) -> None:
        
#         self.house.consume_food(EAT_FOOD_COST)
#         self.satiety += EAT_SATIETY_GAIN
#         print(f"{self.name} eats. Satiety is now {self.satiety}, house food is now {self.house.food}.")

#     def work(self) -> None:
        
#         self.satiety -= WORK_SATIETY_COST
#         self.house.add_money(WORK_MONEY_GAIN)
#         print(f"{self.name} works. Satiety is now {self.satiety}, house money is now {self.house.money}.")

#     def play(self) -> None:
        
#         self.satiety -= PLAY_SATIETY_COST
#         print(f"{self.name} plays. Satiety is now {self.satiety}.")

#     def go_shopping(self) -> None:
        
#         if self.house.has_enough_money(SHOPPING_TRIP_COST):
#             self.house.spend_money(SHOPPING_TRIP_COST)
#             self.house.add_food(SHOPPING_TRIP_FOOD_GAIN)
#             print(
#                 f"{self.name} goes shopping. House food is now {self.house.food}, "
#                 f"house money is now {self.house.money}."
#             )
#         else:
#             print(f"{self.name} wants to go shopping, but there isn't enough money.")

#     def check_survival(self) -> None:
        
#         if self.satiety < 0:
#             self.is_alive = False
#             print(f"{self.name} has run out of satiety and died.")

#     def take_daily_action(self) -> None:
        
#         if not self.is_alive:
#             return

#         die_roll = random.randint(1, 6)

#         if self.satiety < LOW_SATIETY_THRESHOLD:
#             self.eat()
#         elif self.house.food < LOW_FOOD_THRESHOLD:
#             self.go_shopping()
#         elif self.house.money < LOW_MONEY_THRESHOLD:
#             self.work()
#         elif die_roll == 1:
#             self.work()
#         elif die_roll == 2:
#             self.eat()
#         else:
#             self.play()

#         self.check_survival()


# def run_experiment(people: List[Person], total_days: int = SIMULATION_DAYS) -> None:
    
#     for day in range(1, total_days + 1):
#         living_people = [person for person in people if person.is_alive]
#         if not living_people:
#             print(f"\nEveryone has died. Experiment ends on day {day}.")
#             return

#         print(f"--- Day {day} ---")
#         for person in living_people:
#             person.take_daily_action()
#         print()

#     print(f"The experiment concludes after {total_days} days!")
#     for person in people:
#         status = "survived" if person.is_alive else "did not survive"
#         print(f"{person.name} {status} the experiment.")


# def main():
#     shared_house = House()
#     artyom = Person(name="Artyom", house=shared_house)
#     olga = Person(name="Olga", house=shared_house)

#     run_experiment([artyom, olga])


# if __name__ == "__main__":
#     main()

# """
# Blackjack - a simple console implementation of the classic card game.

# Classes:
# - Card: has a suit and a rank, and knows its own blackjack value.
# - Deck: builds a full 52-card deck and deals cards from it without repeats.
# - Player: has a name and a hand of cards, and can calculate its total value.

# Game flow:
# 1. Deal two cards each to the user and the computer (dealer).
# 2. Show the user's hand and ask them to hit or stand, looping until they
#    stand or bust.
# 3. The dealer then plays automatically, hitting until reaching 17 or more.
# 4. The winner is announced: whoever is closer to 21 without going over,
#    with a bust losing automatically and equal totals resulting in a push.
# """

# import random
# from typing import List, Optional

# CARD_RANKS = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]
# CARD_SUITS = ["Hearts", "Diamonds", "Clubs", "Spades"]

# FACE_CARD_VALUE = 10
# ACE_HIGH_VALUE = 11
# ACE_LOW_VALUE = 1
# BLACKJACK_TARGET = 21
# DEALER_MINIMUM_STANDING_VALUE = 17


# class Card:
    

#     def __init__(self, suit: str, rank: str):
#         self.suit = suit
#         self.rank = rank

#     @property
#     def base_value(self) -> int:
        
#         if self.rank in ("J", "Q", "K"):
#             return FACE_CARD_VALUE
#         if self.rank == "A":
#             return ACE_HIGH_VALUE
#         return int(self.rank)

#     def is_ace(self) -> bool:
        
#         return self.rank == "A"

#     def __repr__(self) -> str:
#         return f"{self.rank} of {self.suit}"


# class Deck:
    

#     def __init__(self):
#         self.cards: List[Card] = [
#             Card(suit, rank) for suit in CARD_SUITS for rank in CARD_RANKS
#         ]
#         random.shuffle(self.cards)

#     def deal_card(self) -> Card:
        
#         if not self.cards:
#             raise ValueError("The deck is empty - no more cards to deal.")
#         return self.cards.pop()


# class Player:
    

#     def __init__(self, name: str):
#         self.name = name
#         self.hand: List[Card] = []

#     def receive_card(self, card: Card) -> None:
        
#         self.hand.append(card)

#     def calculate_hand_value(self) -> int:
        
#         total = sum(card.base_value for card in self.hand)
#         remaining_aces = sum(1 for card in self.hand if card.is_ace())

#         while total > BLACKJACK_TARGET and remaining_aces > 0:
#             total -= (ACE_HIGH_VALUE - ACE_LOW_VALUE)
#             remaining_aces -= 1

#         return total

#     def has_busted(self) -> bool:
        
#         return self.calculate_hand_value() > BLACKJACK_TARGET

#     def describe_hand(self) -> str:
        
#         cards_text = ", ".join(str(card) for card in self.hand)
#         return f"{self.name}'s hand: [{cards_text}] (value: {self.calculate_hand_value()})"


# class BlackjackGame:
    

#     def __init__(self):
#         self.deck = Deck()
#         self.user = Player("You")
#         self.dealer = Player("Dealer")

#     def deal_initial_hands(self) -> None:
        
#         for _ in range(2):
#             self.user.receive_card(self.deck.deal_card())
#             self.dealer.receive_card(self.deck.deal_card())

#     def play_user_turn(self) -> None:
        
#         while True:
#             print(self.user.describe_hand())

#             if self.user.has_busted():
#                 print(f"{self.user.name} busted with {self.user.calculate_hand_value()}!")
#                 return

#             player_choice = input("Do you want to (h)it or (s)tand? ").strip().lower()

#             if player_choice == "h":
#                 new_card = self.deck.deal_card()
#                 self.user.receive_card(new_card)
#                 print(f"{self.user.name} draws {new_card}.")
#             elif player_choice == "s":
#                 print(f"{self.user.name} stands with {self.user.calculate_hand_value()}.")
#                 return
#             else:
#                 print("Please enter 'h' to hit or 's' to stand.")

#     def play_dealer_turn(self) -> None:
        
#         print(f"\n{self.dealer.describe_hand()}")
#         while self.dealer.calculate_hand_value() < DEALER_MINIMUM_STANDING_VALUE:
#             new_card = self.deck.deal_card()
#             self.dealer.receive_card(new_card)
#             print(f"{self.dealer.name} draws {new_card}.")
#             print(self.dealer.describe_hand())

#         if self.dealer.has_busted():
#             print(f"{self.dealer.name} busted with {self.dealer.calculate_hand_value()}!")
#         else:
#             print(f"{self.dealer.name} stands with {self.dealer.calculate_hand_value()}.")

#     def determine_winner(self) -> str:
        
#         user_value = self.user.calculate_hand_value()
#         dealer_value = self.dealer.calculate_hand_value()

#         if self.user.has_busted():
#             return f"{self.user.name} busted. {self.dealer.name} wins!"
#         if self.dealer.has_busted():
#             return f"{self.dealer.name} busted. {self.user.name} wins!"
#         if user_value > dealer_value:
#             return f"{self.user.name} wins with {user_value} against {dealer_value}!"
#         if dealer_value > user_value:
#             return f"{self.dealer.name} wins with {dealer_value} against {user_value}!"
#         return f"It's a push! Both hands total {user_value}."

#     def run(self) -> None:
        
#         print("Welcome to Blackjack!\n")
#         self.deal_initial_hands()

#         self.play_user_turn()

#         if not self.user.has_busted():
#             self.play_dealer_turn()

#         print("\n" + self.determine_winner())


# def main():
#     game = BlackjackGame()
#     game.run()


# if __name__ == "__main__":
#     main()


# """
# Tic-Tac-Toe - a two-player console implementation of the classic game.

# Classes:
# - Cell: represents one square on the board, tracking its number and
#   whether (and by whom) it's occupied.
# - Board: holds nine cells arranged in a 3x3 grid, displays itself, and
#   checks for a winner or a full board.
# - Player: has a name and a symbol ("X" or "O"), and chooses a cell to
#   play on their turn.
# """

# from typing import List, Optional

# BOARD_SIZE = 3
# CELL_COUNT = BOARD_SIZE * BOARD_SIZE

# WINNING_LINES = [
#     (0, 1, 2), (3, 4, 5), (6, 7, 8),  # rows
#     (0, 3, 6), (1, 4, 7), (2, 5, 8),  # columns
#     (0, 4, 8), (2, 4, 6),             # diagonals
# ]


# class Cell:
    

#     def __init__(self, cell_number: int):
#         self.cell_number = cell_number
#         self.occupied_by: Optional[str] = None

#     def is_occupied(self) -> bool:
        
#         return self.occupied_by is not None

#     def place_symbol(self, symbol: str) -> None:
        
#         self.occupied_by = symbol

#     def display_value(self) -> str:
        
#         return self.occupied_by if self.is_occupied() else str(self.cell_number)


# class Board:
    

#     def __init__(self):
#         self.cells: List[Cell] = [Cell(cell_number) for cell_number in range(1, CELL_COUNT + 1)]

#     def get_cell(self, cell_number: int) -> Cell:
        
#         return self.cells[cell_number - 1]

#     def is_valid_choice(self, cell_number: int) -> bool:
        
#         if not (1 <= cell_number <= CELL_COUNT):
#             return False
#         return not self.get_cell(cell_number).is_occupied()

#     def is_full(self) -> bool:
        
#         return all(cell.is_occupied() for cell in self.cells)

#     def find_winning_symbol(self) -> Optional[str]:
        
#         for first_index, second_index, third_index in WINNING_LINES:
#             first_cell = self.cells[first_index]
#             second_cell = self.cells[second_index]
#             third_cell = self.cells[third_index]

#             if (
#                 first_cell.is_occupied()
#                 and first_cell.occupied_by == second_cell.occupied_by == third_cell.occupied_by
#             ):
#                 return first_cell.occupied_by

#         return None

#     def display(self) -> None:
        
#         for row_index in range(BOARD_SIZE):
#             row_cells = self.cells[row_index * BOARD_SIZE:(row_index + 1) * BOARD_SIZE]
#             row_text = " | ".join(cell.display_value() for cell in row_cells)
#             print(row_text)
#             if row_index < BOARD_SIZE - 1:
#                 print("-" * len(row_text))


# class Player:
    

#     def __init__(self, name: str, symbol: str):
#         self.name = name
#         self.symbol = symbol

#     def choose_cell(self, board: Board) -> int:
        
#         while True:
#             raw_choice = input(f"{self.name} ({self.symbol}), choose a cell (1-9): ").strip()

#             if not raw_choice.isdigit():
#                 print("Please enter a number between 1 and 9.")
#                 continue

#             cell_number = int(raw_choice)
#             if board.is_valid_choice(cell_number):
#                 return cell_number

#             print("That cell is invalid or already taken. Try again.")


# class TicTacToeGame:
    

#     def __init__(self, first_player: Player, second_player: Player):
#         self.board = Board()
#         self.players = [first_player, second_player]

#     def run(self) -> None:
        
#         print("Welcome to Tic-Tac-Toe!\n")
#         self.board.display()

#         current_player_index = 0
#         while True:
#             current_player = self.players[current_player_index]
#             print()
#             chosen_cell_number = current_player.choose_cell(self.board)
#             self.board.get_cell(chosen_cell_number).place_symbol(current_player.symbol)

#             print()
#             self.board.display()

#             winning_symbol = self.board.find_winning_symbol()
#             if winning_symbol is not None:
#                 print(f"\n{current_player.name} ({winning_symbol}) wins!")
#                 return

#             if self.board.is_full():
#                 print("\nThe board is full. It's a draw!")
#                 return

#             current_player_index = 1 - current_player_index


# def main():
#     player_one = Player(name="Player 1", symbol="X")
#     player_two = Player(name="Player 2", symbol="O")

#     game = TicTacToeGame(player_one, player_two)
#     game.run()


# if __name__ == "__main__":
#     main()