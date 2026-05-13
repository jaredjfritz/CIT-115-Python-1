# Jared Fritz
# Compound Interest
# I liked playing around with the string formatting now that I have a better idea of what's going on.
#
# I struggled the most with the equation because I originally forgot to divide the Interest Rate by 100, so I was looking for the problem in the wrong place.
#
# The reason why I needed to use parenthesis for the formula is because of order of operations. If I wrote it exactly like the formula was, 
# Python would interpret it differently than what I'm trying to do.
#
# 3 things I learned:
# 1. After your feedback from the Planetary Weights project about f-strings, and playing around with formatting myself, I have come to understand it much better!
# 2. I learned how to properly format a formula in Python.
# 3. I learned to read the instructions carefully! I almost didn't add the thousands seperator to the total amount.


# Asking to input required values
fPrincipalInvestmentJF = float(input("Please enter the starting principal: "))
fInterestRateJF = float(input("Now enter the annual interest rate: "))/100
fCompoundingJF = float(input("How many times per year is the interest compounded? "))
fNumberOfPeriods = float(input("How many years will the account earn interest? "))


# Calculating the future value
fFutureValueJF = fPrincipalInvestmentJF * (1 + fInterestRateJF/fCompoundingJF)**(fCompoundingJF * fNumberOfPeriods)


# Displaying results
print(f"After {fNumberOfPeriods} years you will have ${fFutureValueJF:,.2f}!")

# Note: I know the sample output didn't display the 'Number of Periods' variable as a float, 
# but I couldn't get it to display as an integer when no decimals were used as input.