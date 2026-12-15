# Celsius = float(input("Enter Celsius: "))
# Celsius * 100
# print(round((Celsius * 1.8) + 32, 2), "Fahrenheit")

#°C
#------------------------------------------------------
#°F

# Fahrenheit = float(input("Enter Fahrenheit: "))
# Celsius = (Fahrenheit - 32) / 1.8
# print(round(Celsius, 2), "Celsius")

#------------------------------------------------------
#Time


# Minutes = float(input("Enter minutes: "))
# seconds = Minutes * 60
# print(round(seconds, 2), "Seconds")


# Day = int(input("Enter days: "))
# seconds = Day * 24 * 60 * 60
# minutes = Day * 24 * 60
# print(round(seconds, 2), "Seconds", round(minutes, 2), "Minutes")
# print(type(seconds), type(minutes))


#------------------------------------------------------
#Triangle/Angle

#45#45

# Angle1 = float(input("Enter triangle degree: "))
# Angle2 = float(input("Enter triangle degree: "))
# triangle_degree = 180 - Angle1 - Angle2
# print(f"{triangle_degree} Degrees")

#30#60

# Triangle1 = float(input("Enter triangle degree: "))
# Triangle2 = float(input("Enter triangle degree: "))
# third_angle = 180 - Triangle1 - Triangle2
# print(f"The third angle is: {third_angle}")

#------------------------------------------------------
#Great or Less

# Great_less = float(input("Enter number: "))
# Great = 110
# Less = 90

# if Great_less > Great or Great_less < Less:
#     print("True")
# else:
#     print("False")



# Modulo = float(input("Enter number: "))

# if Modulo % 400 == 0:
#     print("True")
# else:
#     print("False")

#------------------------------------------------------
#Car

# Wheel = float(input("Enter wheel radius (in turns): "))
# total_distance = Wheel / (5 * 2)

# print(f"The wheel will pass {round(total_distance, 2)} meters after 5 turns.")



#------------------------------------------------------
#Exercises  
#1


# Total_Slices = float(input("Enter number of pizza slices: "))
# Guests = float(input("Enter number of guests: "))
# slices_per_guest = f"{Total_Slices // Guests}"
# leftover_slices = f"{Total_Slices % Guests}"

# print(f"Each guest gets {slices_per_guest} slices.")
# print(f"Leftover slices: {leftover_slices}")

# if leftover_slices == 0:
#     print("Fair Share!")
# else:
#     print("Leftovers remaining!")


#2
# The_Hyperdrive_Speed = float(input("Enter number of Hyperdrive Speed: "))


# if The_Hyperdrive_Speed <= 0:
#     print("Error: The ship is stationary or moving backward!")
# elif The_Hyperdrive_Speed < 8.5:
#     print("Normal Cruising Speed.")
# else:
#     print("Warning: Hyperdrive over-speed detected!")


