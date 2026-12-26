print("Welcome To The Rollercoaster!")
Height = int(input("Enter your Height: "))
bill = 0
# If Block
if Height >= 120 :
    print("You Can Ride The Rollercoaster")
    # nested If Block
    age = int(input("Enter your age: "))
    if age <= 12 :
        bill = 5
        print("Child ticket are $5")
    elif age <= 18 :
        bill = 7
        print("Youth ticket are $7")
    elif age >= 45 and age <= 55 :
        print("Your ticket is free")
    else :
        bill = 12
        print("Adult ticket are $12")
    photo = input("want an Photo? Type y for Yes or n for No")
    if photo == "y" :
        # Add $3 to the bill
        bill += 3
    print(f"Your Bill is $ {bill}")

else :
    print("You Can't Ride The Rollercoaster")

print("===================================================================")
# Modulo Operator

number = int(input("What is the number you want to check? "))

if number % 2 == 0:
    print("Even")
else:
    print("Odd")

print("===================================================================")

# pizza Delivery Program

print("Welcome to Python Pizza Delivery!")
size = input("What size do you want? S, M, or L ")
pepperoni = input("What pepperoni do you want? Y or N ")
extra_cheese = input("What cheese do you want? Y or N ")
bill = 0
# long way
if size == "S" or size == "s":
    if pepperoni == "Y" or pepperoni == "y":
        if extra_cheese == "Y" or extra_cheese == "y":
            bill = 15 + 2 +1
    if pepperoni == "N" or pepperoni == "n":
        if extra_cheese == "Y" or extra_cheese == "y":
            bill = 15 + 1
    if pepperoni == "Y" or pepperoni == "y":
        if extra_cheese == "N" or extra_cheese == "n":
            bill = 15 + 2
    if pepperoni == "N" or pepperoni == "n":
        if extra_cheese == "N" or extra_cheese == "n":
            bill = 15
elif size == "M" or size == "m":
    if pepperoni == "Y" or pepperoni == "y":
        if extra_cheese == "Y" or extra_cheese == "y":
            bill = 20 + 3 +1
    if pepperoni == "N" or pepperoni == "n":
        if extra_cheese == "Y" or extra_cheese == "y":
            bill = 20 + 1
    if pepperoni == "Y" or pepperoni == "y":
        if extra_cheese == "N" or extra_cheese == "n":
            bill = 20 + 3
    if pepperoni == "N" or pepperoni == "n":
        if extra_cheese == "N" or extra_cheese == "n":
            bill = 20
elif size == "L" or size == "l":
    if pepperoni == "Y" or pepperoni == "y":
        if extra_cheese == "Y" or extra_cheese == "y":
            bill = 25 + 3 +1
    if pepperoni == "N" or pepperoni == "n":
        if extra_cheese == "Y" or extra_cheese == "y":
            bill = 25 + 1
    if pepperoni == "Y" or pepperoni == "y":
        if extra_cheese == "N" or extra_cheese == "n":
            bill = 25 + 3
    if pepperoni == "N" or pepperoni == "n":
        if extra_cheese == "N" or extra_cheese == "n":
            bill = 25

print(f"Your bill is :{bill}.")

print("=========================================================================")
if size == "S" or size == "s":
    bill = 15
elif size == "M" or size == "m":
    bill = 20
elif size == "L" or size == "l":
    bill = 25
else:
    print("please enter either 'S' or 'M' or 'L'")

if pepperoni == "Y" or pepperoni == "y":
    if size == "S" or size == "s":
        bill = bill + 2
    else :
        bill = bill + 3

if extra_cheese == "Y" or extra_cheese == "y":
    bill = bill + 1

print(f"Your bill is :{bill}.")

print("=============================================================================")
print("Welcome to Treasure Island. Your mission is to find the treasure.")

print('''
*******************************************************************************
          |                   |                  |                     |
 _________|________________.=""_;=.______________|_____________________|_______
|                   |  ,-"_,=""     `"=.|                  |
|___________________|__"=._o`"-._        `"=.______________|___________________
          |                `"=._o`"=._      _`"=._                     |
 _________|_____________________:=._o "=._."_.-="'"=.__________________|_______
|                   |    __.--" , ; `"=._o." ,-"""-._ ".   |
|___________________|_._"  ,. .` ` `` ,  `"-._"-._   ". '__|___________________
          |           |o`"=._` , "` `; .". ,  "-._"-._; ;              |
 _________|___________| ;`-.o`"=._; ." ` '`."\` . "-._ /_______________|_______
|                   | |o;    `"-.o`"=._``  '` " ,__.--o;   |
|___________________|_| ;     (#) `-.o `"=.`_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
/______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_
____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____
/______/______/______/______/______/______/______/______/______/______/[TomekK]
*******************************************************************************
''')

print("Welcome to Treasure Island. Your mission is to find the treasure.")

print("You're at a cross road. Where do you want to go?")
cross_road = input('Type "left" or "right": ').lower()

if cross_road == "left":
    print("You cross road!")
    print("You've come to a lake. There is an island in the middle of the lake.")
    lake = input("Type 'wait' to wait for a boat. Type 'swim' to swim across. ").lower()

    if lake == "wait":
        print("You cross lake!")
        print("You arrive at the island unharmed. There is a house with 3 doors.")
        door = input("One red, one yellow and one blue. Which colour do you choose? ").lower()

        if door == "red":
            print("Burned by fire. Game Over.")
        elif door == "yellow":
            print("You Win!")
        elif door == "blue":
            print("Eaten by beasts. Game Over.")
        else:
            print("Game Over.")
    else:
        print("Attacked by trout. Game Over.")
else:
    print("Fall into a hole. Game Over.")
