# Jared Fritz
# Compound Interest With Loops
# I liked using the loops when it came to getting user input. It's nice that I don't have to restart the program every time!
#
# I struggled the most with the formula becuase I was never able to get it 100% accurate. I'm not sure what I did wrong.
#
# For loops use an iterator like i and while loops don't! That's pretty much the difference between them if you don't count syntax.
#
# 3 things I learned:
# 1. I learned how to break and continue loops .
# 2. I learned how to iterate a for loop.
# 3. I learned to read the instructions carefully! I almost didn't add the thousands seperator to the total month amount. Second time this has happened in a project!

# Asking to input required values + error checking!
# Deposit
while(True):
    try:
        fDepositJF = float(input("Please enter the starting deposit: "))
    except ValueError:
        print("Enter a valid number!")
        continue

    if fDepositJF > 0.0:
        break
    else:
        print("Input a number greater than 0!")

# Intereset Rate
while(True):
    try:
        fInterestRateJF = (float(input("Now enter the annual interest rate %: "))/100)/12
    except ValueError:
        print("Enter a valid number!")
        continue

    if fInterestRateJF > 0.0:
        break
    else:
        print("Input a number greater than 0!")

# Number of Months
while(True):
    try:
        iNumberOfMonthsJF = int(input("How many months will the account earn interest? "))
    except ValueError:
        print("Enter a valid number!")
        continue

    if iNumberOfMonthsJF > 0:
        break
    else:
        print("Input a number greater than 0!")

#Goal
while(True):
    try:
        fGoalJF = float(input("What is the Goal Amount? "))
    except ValueError:
        print("Enter a valid number!")
        continue

    if fGoalJF >= 0.0:
        break
    else:
        print("Input a number that isn't negative!")



# Calculating Interest for specified number of months
fAccountBalanceJF = fDepositJF
for i in range(iNumberOfMonthsJF):
    fAccountBalanceJF += fDepositJF * fInterestRateJF
    print(f"Month {i+1}: ${fAccountBalanceJF:,.2f}")



# Finding how many months it would take to reach goal
fAccountBalanceJF = fDepositJF
iTotalMonthsJF = 0
while(fAccountBalanceJF < fGoalJF):
    iTotalMonthsJF += 1
    fAccountBalanceJF += fDepositJF * fInterestRateJF

# Displaying results
print(f"It will take {iTotalMonthsJF:,} months to reach your goal of ${fGoalJF:,.2f}!")