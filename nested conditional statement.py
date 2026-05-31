# task 1 

# Write a program to check whether the student can take an exam or not.
# Students will be allowed only in two conditions: If they have a medical cause (‘Y’ for yes and ‘N’ for no). If yes, then they will be allowed. 
# If No, then check attendance If attendance is above 75, then allowed; otherwise, not allowed.

condition = (input("Enter Y or N if u have a medical condition: "))
if condition == "Y":
    print("You are allowed")
else:
    attendance = float(input("Enter your attendance: "))
    if attendance >= 75:
        print("You are allowed")
    else:
        print("Sorry you aren't allowed")



# task 2

# Write a program to calculate the electricity bill. The bill is calculated by checking the number of units consumed. 
# Suppose the user is consuming less than 50 units. The per-unit cost will be 2.60, and the tax on that bill will be 25.
# If a user is consuming more than 50 but less than 100. Then the per-unit cost will be 3.25, and the tax on that bill will
# be 35 If the user is coming more than 100 and less than 200. Then the per-unit cost will be 5.26, and the tax will be 45
# And above 200, the cost of the unit is 8.45, and the tax is 75.

units = int(input("Enter units used: "))
if units <= 50:
    bill = units*2.60 + 25
    print(bill)
elif units > 50 and units < 100:
    bill = units*3.25 +35
    print(bill)
elif units > 100 and units < 200:
    bill = units*5.25 + 45
    print(bill)
elif units > 200:
    bill = units*8.45 + 75
    print(bill)



# task 3

# Write a program to select a ride according to your preference. The ride is divided into two major categories:
# 1. Bike 2. Car And further, bikes and cars are divided into 2 subcategories. To give the user better selection options.

vehicle1 = input("what vehicle would be your preference, bike or car: ")
if vehicle1 == "bike":
    bike1 = input("what type of bike do u want: ")
    print(bike1)
elif vehicle1 == "car":
    car1 = input("what type of car do u want: ")
    print(car1)