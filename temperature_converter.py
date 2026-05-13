# Jared Fritz
# Temperature Converter
# I liked figuring out the error detection. I originally put it as its own if statement for some reason until I realized it could just be put 
# at the end of the if-elif-else statement I already had!
#
# What I struggled with the most was staying organised as I was coding this. I just kept jumping from one thing to another and that messed 
# me up when I had to fix some issues!
#
# I used if/elif/else because this allowed me to do the error checking and checking the unit of measurement in the same statement.
# It also works out because if/else only checks one condition while if/elif/else checks two!
#
# 3 things I learned:
# 1. I learned how to take advantage of if/elif/else statments to properly check user input.
# 2. I learned to be careful about where I put my variables. I mixed up fTempEnteredJF and sUnitEnteredJF quite a bit because they were named so similarly!
# 3. I learned to slow down so I don't make many mistakes by jumping around the project.


# Welcome message
print("Welcome to Jared Fritz's Temperature Converter!")

# Ask for input
fTempEnteredJF = float(input("Please enter a temperature: "))
sUnitEnteredJF = input("Now enter the unit of measurement (F or C): ")

# Determine unit of measurement and calculate
if sUnitEnteredJF == "C" or sUnitEnteredJF == "c":
    if fTempEnteredJF > 100:
            print("Temp can not be > 100")
    else:
        fFarenheitConversionJF = ((9.0/5.0) * fTempEnteredJF) + 32
        print(f"The Farenheit equivalent is {fFarenheitConversionJF:.1f}")
elif sUnitEnteredJF == "F" or sUnitEnteredJF == "f":
    if fTempEnteredJF > 212:
        print("Temp can not be > 212")
    else:
        fCelsiusConversionJF = (5.0/9.0) * (fTempEnteredJF - 32)
        print(f"The Celsius equivalent is {fCelsiusConversionJF:.1f}")
else:
    sUnitEnteredJF = print("Enter F or C!")