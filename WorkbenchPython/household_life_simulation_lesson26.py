# class MyDict(dict):

#     def get(self, key, default=0):

#         return super().get(key, default)

# def demonstrate_my_dict():

#     inventory = MyDict(apples=10, bananas=5)

#     print("Value for 'apples':", inventory.get("apples"))
#     print("Value for 'oranges' (missing key):", inventory.get("oranges"))
#     print("Value for 'oranges' with custom default:", inventory.get("oranges", -1))


# if __name__ == "__main__":
#     demonstrate_my_dict()

# --------------------------------------------------------------------------------
# import random

# class House:

#     def __init__(self, money=100, food=50, cat_food=30, dirt=0):
#         self._money = money
#         self._food = food
#         self._cat_food = cat_food
#         self._dirt = dirt


#     def get_money(self):
#         return self._money
    
#     def get_food(self):
#         return self._food
    
#     def get_cat_food(self):
#         return self._cat_food
    
#     def get_dirt(self):
#         return self._dirt
    
#     def add_money(self, amount):
#         self._money += amount

#     def spend_money(self, amount):
#         if amount > self._money:
#             return False
#         self._money -= amount
#         return True

#     def add_food(self, amount):
#         self._food += amount

#     def take_food(self, amount):
#         taken = min(amount, self._food)
#         self._food -= taken
#         return taken

#     def add_cat_food(self, amount):
#         self._cat_food += amount
        
#     def take_cat_food(self, amount):
#         taken = min(amount, self._cat_food)
#         self._cat_food -= taken
#         return taken

#     def add_dirt(self, amount):
#         self._dirt += amount

#     def clean(self, amount):
#         removed = min(amount, self._dirt)
#         self._dirt -= removed
#         return removed

# class Being:


#     def __init__(self, name):
#         self._name = name
#         self._satiety = 30
#         self.alive = True

#     def get_name(self):
#         return self._name
    
#     def get_satiety(self):
#         return self._satiety

#     def is_alive(self):
#         return self.alive

#     def _change_satiety(self, amount):
#         self._satiety += max==(0, self._satiety + amount)
#         if self._satiety <= 0:
#             self.die("starvation")

#     def _die(self, cause):
#         self.alive = False
#         print(f"{self._name} died of {cause}.")

#     def apply_action_cost(self):
#         self._change_satiety(-10)


# class Person(Being):

#     def __init__(self, name):
#         super().__init__(name)
#         self._happiness = 100

#     def get_happiness(self):
#         return self._happiness

#     def _change_happiness(self, amount):
#         self._happiness += amount
#         if self._happiness < 10:
#             self.die("depression")

#     def eat(self, house):
#         eaten = house.take_food(30)
#         self._change_satiety(eaten)
#         print(f"{self._name} ate {eaten} food.")
#         return eaten

#     def pet_cat(self, cat):
#         self._change_happiness(5)
#         print(f"{self._name} petted the {cat.get_name()}.")
#         self.apply_action_cost()

#     def apply_dirt_penalty(self):
#         self._change_happiness(-10)

#     def get_possible_actions(self):
#         return ["eat"]

# class Husband(Person):

#     def work(self, house):
#         house.add_money(150)
#         print(f"{self._name} worked for 150 dollars.")
#         self.apply_action_cost()

#     def play(self):
#         self._change_happiness(20)
#         print(f"{self._name} played.")
#         self.apply_action_cost()

#     def get_possible_actions(self):
#         return ["work", "play", "eat"]

# class Wife(Person):

#     GROCERY_COST = 10
#     GROCERY_FOOD_AMOUNT = 10
#     FUR_COAT_COST = 350
#     FUR_COAT_HAPPINESS_BONUS = 60
#     MAX_CLEANING = 100

#     def buy_groceries(self, house):
#         if house.spend_money(Wife.GROCERY_COST):
#             house.add_food(Wife.GROCERY_FOOD_AMOUNT)
#             print(f"{self._name} bought groceries.")
#             self.apply_action_cost()
#             print(f"{self._name} has {house.get_food()} food left.")

#         else:
#             print(f"{self._name} could not afford groceries.")

#         self.apply_action_cost()

#     def buy_fur_coat(self, house):
#         bought = house.spend_money(Wife.FUR_COAT_COST)
#         if bought:
#             self._change_happiness(Wife.FUR_COAT_HAPPINESS_BONUS)
#             print(f"{self._name} bought fur coat.")
#             self.apply_action_cost()
#         else:
#             print(f"{self._name} could not afford fur coat.")

#         self.apply_action_cost()
#         return bought

#     def clean(self, house):
#         cleaned = house.clean(Wife.MAX_CLEANING)
#         if cleaned > 0:
#             self._change_happiness(cleaned * 10)
#             print(f"{self._name} cleaned {cleaned} square meters.")
#             self.apply_action_cost()

#         self.apply_action_cost()

#     def get_possible_actions(self):
#         return ["buy_groceries", "buy_fur_coat", "clean", "eat"]

# class Cat(Being):

#     MAX_FOOD_PER_MEAL = 10
#     FOOD_TO_SATIETY_RATIO = 2
#     TEAR_WALLPAPER_DIRT = 5

#     def eat(self, house):
#         eaten = house.take_cat_food(Cat.MAX_FOOD_PER_MEAL)
#         self._change_satiety(eaten * Cat.FOOD_TO_SATIETY_RATIO)
#         print(f"{self._name} ate {eaten} food.")
#         return eaten

#     def play(self):
#         self._change_satiety(10)
#         print(f"{self._name} played.")
#         self.apply_action_cost()


#     def tear_wallpaper(self, house):
#         wallpaper = house.clean(Cat.TEAR_WALLPAPER_DIRT)
#         if wallpaper > 0:
#             self._change_satiety(wallpaper * 10)
#             print(f"{self._name} tore {wallpaper} wallpapers.")
#             self.apply_action_cost()

#     def get_possible_actions(self):
#         return ["eat", "sleep","tear_wallpaper"]
    


#--------------------------------------------------------------------------------
#     def __str__(self):

#         if self._tasks.is_empty():
#             return "No tasks."

#         tasks_by_priority = {}
#         for task in self._tasks:
#             tasks_by_priority.setdefault(task.priority, []).append(task.description)

#         lines = []
#         for priority in sorted(tasks_by_priority):
#             descriptions = "; ".join(tasks_by_priority[priority])
#             lines.append(f"{priority} {descriptions}")
#         return "\n".join(lines)


# if __name__ == "__main__":
#     manager = TaskManager()
#     manager.new_task("clean up", 4)
#     manager.new_task("wash dishes", 4)
#     manager.new_task("rest", 1)
#     manager.new_task("eat", 2)
#     manager.new_task("submit homework", 2)
#     print(manager)

#     print("\n--- Bonus: duplicates and removal ---")
#     manager.new_task("rest", 3)  
#     manager.remove_task("wash dishes")
#     print(manager)