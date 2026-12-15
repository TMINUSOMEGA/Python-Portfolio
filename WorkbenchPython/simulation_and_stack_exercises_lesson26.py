# import random


# class House:


#     def __init__(self):
#         self.money = 100
#         self.food = 50
#         self.cat_food = 30
#         self.dirt = 0


# class Being:


#     def __init__(self, name):
#         self.name = name
#         self.satiety = 30
#         self.alive = True

#     def lose_satiety(self, amount=10):

#         self.satiety = max(0, self.satiety - amount)
#         if self.satiety == 0:
#             self.alive = False
#             print(f"{self.name} died of starvation.")


# class Person(Being):


#     def __init__(self, name):
#         super().__init__(name)
#         self.happiness = 100

#     def change_happiness(self, amount):

#         self.happiness += amount
#         if self.happiness < 10:
#             self.alive = False
#             print(f"{self.name} died of depression.")

#     def eat(self, house):
#         eaten = min(30, house.food)
#         house.food -= eaten
#         self.satiety = min(100, self.satiety + eaten)
#         print(f"{self.name} eats {eaten} food.")

#     def pet_cat(self, cat):
#         self.change_happiness(5)
#         print(f"{self.name} pets {cat.name}.")
#         self.lose_satiety()


# class Husband(Person):
#     """Can eat, play or work."""

#     def work(self, house):
#         house.money += 150
#         print(f"{self.name} goes to work, earns 150.")
#         self.lose_satiety()

#     def play(self):
#         self.change_happiness(20)
#         print(f"{self.name} plays.")
#         self.lose_satiety()

#     def act(self, house, cat):
#         action = random.choice(["eat", "play", "work", "pet_cat"])
#         if action == "eat":
#             self.eat(house)
#         elif action == "play":
#             self.play()
#         elif action == "work":
#             self.work(house)
#         elif action == "pet_cat" and cat.alive:
#             self.pet_cat(cat)


# class Wife(Person):


#     def buy_groceries(self, house):
#         if house.money >= 10:
#             house.money -= 10
#             house.food += 10
#             print(f"{self.name} buys groceries.")
#         else:
#             print(f"{self.name} has no money for groceries.")
#         self.lose_satiety()

#     def buy_fur_coat(self, house):
#         if house.money >= 350:
#             house.money -= 350
#             self.change_happiness(60)
#             print(f"{self.name} buys a fur coat!")
#         else:
#             print(f"{self.name} can't afford a fur coat.")
#         self.lose_satiety()

#     def clean(self, house):
#         removed = min(100, house.dirt)
#         house.dirt -= removed
#         print(f"{self.name} cleans {removed} dirt.")
#         self.lose_satiety()

#     def act(self, house, cat):
#         action = random.choice(["eat", "buy_groceries", "buy_fur_coat", "clean", "pet_cat"])
#         if action == "eat":
#             self.eat(house)
#         elif action == "buy_groceries":
#             self.buy_groceries(house)
#         elif action == "buy_fur_coat":
#             self.buy_fur_coat(house)
#         elif action == "clean":
#             self.clean(house)
#         elif action == "pet_cat" and cat.alive:
#             self.pet_cat(cat)


# class Cat(Being):


#     def eat(self, house):
#         eaten = min(10, house.cat_food)
#         house.cat_food -= eaten
#         self.satiety = min(100, self.satiety + eaten * 2)
#         print(f"{self.name} eats {eaten} cat food.")

#     def sleep(self):
#         print(f"{self.name} sleeps.")
#         self.lose_satiety()

#     def tear_wallpaper(self, house):
#         house.dirt += 5
#         print(f"{self.name} tears the wallpaper.")
#         self.lose_satiety()

#     def act(self, house):
#         action = random.choice(["eat", "sleep", "tear_wallpaper"])
#         if action == "eat":
#             self.eat(house)
#         elif action == "sleep":
#             self.sleep()
#         elif action == "tear_wallpaper":
#             self.tear_wallpaper(house)


# def run_simulation(days=365):

#     house = House()
#     husband = Husband("Ivan")
#     wife = Wife("Marina")
#     cat = Cat("Barsik")

#     survived = 0
#     for day in range(1, days + 1):
#         if not (husband.alive or wife.alive or cat.alive):
#             break

#         print(f"\n--- Day {day} ---")
#         if husband.alive:
#             husband.act(house, cat)
#         if wife.alive:
#             wife.act(house, cat)
#         if cat.alive:
#             cat.act(house)

#         house.dirt += 5
#         if house.dirt > 90:
#             print("The house is too dirty, everyone is unhappy.")
#             for person in (husband, wife):
#                 if person.alive:
#                     person.change_happiness(-10)

#         survived = day

#     print("\n===== SUMMARY =====")
#     print(f"Days survived: {survived}")
#     print(f"Money left: {house.money}")
#     print(f"Ivan alive: {husband.alive}")
#     print(f"Marina alive: {wife.alive}")
#     print(f"Barsik alive: {cat.alive}")


# if __name__ == "__main__":
#     run_simulation()


#--------------------------------------------------------------------------------
# class Stack:


#     def __init__(self):

#         self._items = []

#     def push(self, item):

#         self._items.append(item)

#     def pop(self):

#         if self.is_empty():
#             raise IndexError("pop from an empty stack")
#         return self._items.pop()

#     def peek(self):

#         return self._items[-1] if not self.is_empty() else None

#     def is_empty(self):

#         return len(self._items) == 0

#     def __len__(self):

#         return len(self._items)

#     def __iter__(self):

#         return iter(self._items)


# class Task:


#     def __init__(self, description, priority):
#         self.description = description
#         self.priority = priority


# class TaskManager:


#     def __init__(self):

#         self._tasks = Stack()

#     def _find_task(self, description):

#         for task in self._tasks:
#             if task.description == description:
#                 return task
#         return None

#     def new_task(self, description, priority):

#         existing_task = self._find_task(description)
#         if existing_task is not None:
#             print(f"'{description}' already exists; updating its priority to {priority}.")
#             existing_task.priority = priority
#             return
#         self._tasks.push(Task(description, priority))
#         print(f"Added task '{description}' with priority {priority}.")

#     def remove_task(self, description):

#         temporary_stack = Stack()
#         removed_task = None

#         while not self._tasks.is_empty():
#             current_task = self._tasks.pop()
#             if removed_task is None and current_task.description == description:
#                 removed_task = current_task
#                 continue
#             temporary_stack.push(current_task)

#         while not temporary_stack.is_empty():
#             self._tasks.push(temporary_stack.pop())

#         if removed_task is not None:
#             print(f"Removed task '{description}'.")
#         else:
#             print(f"No task named '{description}' was found.")
