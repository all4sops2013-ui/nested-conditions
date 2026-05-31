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