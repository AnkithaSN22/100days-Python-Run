# Subscripting
print("hello"[4])

# String
print("123" + "456")

# Integer = Whole Number
print(123 +456)
print(1_123 +2_345)

# Float = Floating Point Number
print(2.4567)

# Boolean
print(True)
print(False)

len("hello")

print(type("hello"))
print(type(123))
print(type(3.14))
print(type(True))

# Type Casting
print(int("234") + int("456"))

# assignment question
print("number of letters in your name: " + str(len(input("what is your name\n"))))

# Mathematical operators
print(1 + 2)
print(7 - 3)
print(7 * 3)
print(6 / 3) # division always results in floating value
print(6 // 3)
print(2 ** 3)
print(2 % 4)

print(3 * 3 + 3 / 3 -3)  # 1[3 * 3 = 9] 2[3 / 3 = 1] 3[9 + 1 = 10] 4[10 - 3 = 7]
print(3 * (3 + 3) / 3 -3) # output 3

# BMI using round function
bmi = 84 / 1.65 ** 2
print(bmi)                   # output: 30.85399449035813
print(int(bmi))              # output: 30
print(round(bmi))            # output: 31
print(round(bmi, 2))         # output: 30.85

#Assignment operator
score = 0
# User scores a point
score += 1
print(score)                    # output: 1


# f-strings
score = 0
height = 0.1
is_weight = True
print(f"Your score is {score}, Your height is {height} your weight {is_weight}")

print("welcome to tip calculator!")
total_bill = float(input("enter the total bill:\n "))
tip = float(input("How much tip would you like to give? 10,12,or 15?\n "))
people = float(input("How many people to split the bill?\n "))
amount_percentage = (total_bill * tip) / 100
total_amount = (total_bill + amount_percentage) / people
print(f"Each person should pay ${total_amount:.2f}")
