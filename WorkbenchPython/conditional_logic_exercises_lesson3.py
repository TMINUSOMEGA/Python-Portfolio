# Number = int(input("Enter a number: "))
# if Number % 2 == 0:
#     print("Even")
# else:
#     print("Odd")

#------------------------------------------------------

# dog_age = int(input("Enter your dog's age: "))
# if dog_age <= 2:
#     human_age = dog_age * 10.5
#     print(f"Your dog's age in human years is: {human_age}")
# else:
#     human_age = 21 + (dog_age - 2) * 4
#     print(f"Your dog's age in human years is: {human_age}")


#------------------------------------------------------


# vowel = input("Enter a letter: ")
# consonant = input("Enter a number: ")

# if consonant in "1234567890!@#$%^&*()_+=-[]{};':\"\\|,.<>/?y":
#     print("Consonant")

# else:
#     print("Not a consonant")

# if vowel in "abcdefghijklmnopqrstuvwxyz":
#     print("Vowel")
# else:
#     print("Not a vowel")

#------------------------------------------------------

# month = int(input("Enter month number: "))
# if month == 1 or month == 3 or month == 5 or month == 7 or month == 8 or month == 10 or month == 12:
#     print("31 days")
# elif month == 4 or month == 6 or month == 9 or month == 11:
#     print("30 days")
# elif month == 2:
#     print("28 or 29 days")
# else:
#     print("Invalid month number")

#------------------------------------------------------
   
# user = float(input("Enter decibel level: "))
# Table_noises = {"jackhammer": 130, "gas lawnmower": 106, "alarm clock": 70, "quiet room": 40}
# print(f"Sound level of {user} decibels is: {user} decibels")
# if user in Table_noises.values():
#     print(f"The sound level of {user} decibels is in the table.")
# smaller = min(Table_noises.values())
# if user < smaller:
#     print(f"The sound level of {user} decibels is smaller than the smallest sound level in the table.")
# larger = max(Table_noises.values())
# if user > larger:
#     print(f"The sound level of {user} decibels is larger than the largest sound level in the table.")
# if user not in Table_noises.values() and user > smaller and user < larger:
#     print(f"The sound level of {user} decibels is not in the table, but it is between the smallest and largest sound levels in the table.")


#------------------------------------------------------


# triangle_lengths = float(input("Enter triangle lengths of sides: "))
# equilateral = triangle_lengths * 3 
# isosceles = triangle_lengths * 2
# scalene = triangle_lengths * 1.5

# user = input("Enter triangle type (equilateral, isosceles,): ")
# if user == "equilateral":
#     print(f"The perimeter of the equilateral triangle is: {equilateral}")
# elif user == "isosceles":
#     print(f"The perimeter of the isosceles triangle is: {isosceles}")   
# else:
#     print(f"The perimeter of the scalene triangle is: {scalene}")


#------------------------------------------------------


# Notes_Names = {   
#     "D4": 293.66,
#     "E4": 329.63,
#     "F4": 349.23,
#     "G4": 392.00,
#     "A4": 440.00,
#     "B4": 493.88,
#     "C0": 16.35,
#     "C1": 32.70,
#     "C2": 65.41,
#     "C3": 130.81,
#     "C4": 261.63,   
#     "C5": 523.25,
#     "C6": 1046.50,
#     "C7": 2093.00,
#     "C8": 4186.01}

# Frequency = {
#     261.63, 
#     293.66,
#     329.63,
#     349.23,
#     392.00,
#     440.00,
#     493.88,
#     16.35,
#     32.70,
#     65.41,
#     130.81,
#     261.63,
#     523.25,
#     1046.50,
#     2093.00,
#     4186.01}

# user = float(input("Enter frequency: "))
# if user in Frequency:
#     for note, freq in Notes_Names.items():
#         if freq == user:
#             print(f"The note corresponding to the frequency {user} Hz is: {note}")
# if cumbersome := user not in Frequency:
#     print(f"The frequency {user} Hz is not in the table of notes.")
# if inelegant := user < min(Frequency):
#     print(f"The frequency {user} Hz is smaller than the smallest frequency in the table.")
# if unnaceptable := user > max(Frequency):
#     print(f"The frequency {user} Hz is larger than the largest frequency in the table.")

#------------------------------------------------------

# user = input("Enter License Plate: ").strip().upper()

# old_license_plates = {
#     "ABC123",
#     "XYZ789",
#     "LMN456",
#     "DEF321",
#     "GHI654"
# } 

# new_license_plates = {
#     "JKL789",
#     "MNO012",
#     "PQR345",
#     "STU678",
#     "VWX901"
# }


# if user in old_license_plates:
#     print(f"The license plate {user} is valid as an older style license plate.")

# elif user in new_license_plates:
#     print(f"The license plate {user} is valid as a new style license plate.")

# else:
#     print(f"The license plate {user} is not valid for either style of license plate.")


#------------------------------------------------------

# user = float(input("Enter number: "))  
# int1 = float(input("Enter first number: "))
# int2 = float(input("Enter second number: "))
# if user > int1 and user > int2:
#     print(f"The number {user} is greater than both numbers.")

#------------------------------------------------------
# user = float(input("Enter number: "))  
# age1 = float(input("Enter first number: "))
# age2 = float(input("Enter second number: "))
# age3 = float(input("Enter third number: "))
# if user > age1 and user > age2 and user > age3:
#     print(f"The number {user} is greater than all three numbers.")

#------------------------------------------------------



# num_str = input("INPUT : ").strip()
# reversed_str = num_str[::-1]
# print(f"OUTPUT : {reversed_str}")

#------------------------------------------------------

# age = float(input("Enter age: "))
# sex = input("Enter sex (MALE/FEMALE): ").strip().upper()
# place_of_service = input("Enter place of service (ARMY/NAVY/AIR FORCE/MARINES): ").strip().upper()
# if age >= 18 and sex and place_of_service in ["ARMY", "NAVY", "AIR FORCE", "MARINES"]:
#     print("Eligible for military service.")
# else:
#     print("Not eligible for military service.")

#------------------------------------------------------
# import random

# choices = ["ROCK", "PAPER", "SCISSORS"]

# user_choice = input("Enter your move (ROCK/PAPER/SCISSORS): ").strip().upper()

# if user_choice in choices:
#     pc_choice = random.choice(choices)
#     print(f"You chose: {user_choice}")
#     print(f"PC chose: {pc_choice}")


#     if user_choice == pc_choice:
#         print("It's a tie!")
#     elif (
#         (user_choice == "ROCK" and pc_choice == "SCISSORS") or
#         (user_choice == "PAPER" and pc_choice == "ROCK") or
#         (user_choice == "SCISSORS" and pc_choice == "PAPER")
#     ):
#         print("You win!")
#     else:
#         print("PC wins!")
# else:
#     print(f"'{user_choice}' is not a valid move.")

#------------------------------------------------------

# import random

# user_followers = int(input("Enter your follower count: "))

# pc_followers = random.randint(100, 10000)

# print(f"\nYour followers: {user_followers}")
# print(f"PC's followers: {pc_followers}")
# print("-" * 30)

# if user_followers > pc_followers * 1.20:
#     print(f"You have over 20% more followers than the PC. You are the blogger!")
# else:
#     print(f"You do not have 20% more followers than the PC. PC is the blogger!")

#------------------------------------------------------

# Car = int(round(float(input('Enter Km: ')), 0))
# Pc_time_min = 3.0 
# delay = (Pc_time_min) * 0.10
# User_time_min = Pc_time_min + delay
# User_time_hours = User_time_min / 60.0
# speed_car = Car / User_time_hours


# print(f'Distance = {Car} km')
# print(f'Delay = {delay} minutes ({delay* 60:.0f} seconds)')
# print(f'Speed = {speed_car:.2f} km/h')

#------------------------------------------------------
#1


# customer = float(input("Enter order amout (AMD): "))
# discount_rates = 0.15

# if customer >=1000:
#     discount = customer * discount_rates
#     final_amount = customer - discount

#     print(f"Order amount: {customer:.2f} AMD")
#     print(f"Discount: {discount:.2f} AMD")
#     print(f"Final amount: {final_amount:.2f} AMD")
# else:
#     print(f"Order amount: {customer:.2f} AMD")
#     print("Discount: 0 AMD")
#     print(f"Final amount: {customer:.2f} AMD")


#------------------------------------------------------
#2

# hours = input("Enter start hours (0-23):")
# minutes = input("Enter start minutes (0-59):")
# total_movie_duration = input("Enter total movie duration (minutes):")
# start_time = int(hours) * 60 + int(minutes)
# end_time = start_time + int(total_movie_duration)
# end_hours = (end_time // 60) % 24
# end_minutes = end_time % 60
# print(f"Start time: {hours}:{minutes}")
# print(f"End time: {end_hours}:{end_minutes}")

#------------------------------------------------------

# Color_phone = input("Enter phone color: ").strip().upper()
# Model_phone = input("Enter phone model: ").strip().upper()

# buy_phone = {
#     "BLACK", "IPHONE 13 PRO",
#     "WHITE", "IPHONE 13",
#     "SILVER", "IPHONE 12 PRO",
#     "GOLD", "IPHONE 12",
#     "ALUMINIUM", "IPHONE 11 PRO",
#     "PURPLE", "IPHONE 11",
#     "TEAL", "IPHONE XR",
#     }

# if Color_phone and Model_phone in buy_phone:
#     print("You can buy this phone")
# else:
#     print("There's no such phone or you can not buy this phone")

#------------------------------------------------------

# question1 = input("What is the capital of Armenia? ")
# question2 = input("What is the capital of Turkey? ")
# question3 = input("What is the capital of Georgia? ")
# question4 = input("What is the capital of Iran? ")
# question5 = input("What is the capital of Azerbaijan? ")

# if question1 == "Yerevan":
#     print("Correct")
# else:
#     print("Incorrect")

# if question2 == "Ankara":
#     print("Correct")
# else:
#     print("Incorrect")

# if question3 == "Tbilisi":
#     print("Correct")
# else:
#     print("Incorrect")

# if question4 == "Tehran":
#     print("Correct")
# else:
#     print("Incorrect")

# if question5 == "Baku":
#     print("Correct")
# else:
#     print("Incorrect")

#------------------------------------------------------

# min_year = int(input("Enter minimum year: "))
# max_year = int(input("Enter maximum year: "))
# min_age = int(input("Enter minimum age: "))
# max_age = int(input("Enter maximum age: "))

# requirment = {
#     "min_year": min_year,
#     "max_year": max_year,
#     "min_age": min_age,
#     "max_age": max_age
# }
# if requirment["min_year"] <= 2025 <= requirment["max_year"]:
#     if requirment["min_age"] <= 17 <= requirment["max_age"]:
#         print("You're Hired")
# else:
#     print("You're not Hired")


#------------------------------------------------------



# Model_Car = input("Enter your car model: ").strip().upper()
# Model_Car_Date = input("Enter your car date: ").strip().upper()

# Car_Models = {
#     "FORD F150",
#     "FORD F200",
#     "FORD F250",
#     "FORD F300",
# }

# Car_Dates = {
#     "2016",
#     "2017",
#     "2018",
#     "2019",
#     "2020",
#     "2021",
#     "2022",
#     "2023",
#     "2024",
#     "2025",
#     "2026",
#     "2027",
#     "2028",
#     "2029",
#     "2030",
# }

# if Model_Car in Car_Models:
#     print("You can buy your dream car")
# elif Model_Car_Date in Car_Dates:
#     print("You can buy your dream car")
# else:
#     print("There's no such car or you can not buy this car")


#------------------------------------------------------

# a = 6
# b = 6
# result = (a+b)**3
# print(f"(a+b)^3 = {result}") 


# result = (5 + 6)**3
# print(f"(5 + 6)^3 = {result}") 


#------------------------------------------------------

# import random


# print(random.randint(1 , 10))
# if random.randint(1 , 10) % 5 :
#     print("True")
# else:
#     print("False")


#------------------------------------------------------


# def FACTORIAL(n):
#     result = 1 * 2
#     for i in range(1, n+1):
#         result *= i
#     return result

# number = int(input("Enter a number: "))
# print(f"{number}! = {FACTORIAL(number)}")


#------------------------------------------------------


# Tobacco = int(input("Enter tobacco: "))
# result = Tobacco * 0.05
# print(f"You have smoked {result:.1f} cigarettes")


#------------------------------------------------------

# grams = int(input("Enter water grams: "))
# ml = grams * 1.0
# mg = grams * 1000.0
# liters = grams / 1000.0

# print(f"You have {ml:.1f} of Water Milliliters")
# print(f"You have {mg:.1f} of Water Milligrams")
# print(f"You have {liters:.1f} of Water Liters")

#------------------------------------------------------

# gold_ounces = int(input("Enter gold ounces: "))
# gold_grams = gold_ounces * 31.1034768
# gold_kilograms = gold_grams / 1000.0

# print(f"You have {gold_grams:.1f} of gold grams")
# print(f"You have {gold_kilograms:.1f} of gold kilograms")