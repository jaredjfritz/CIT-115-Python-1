# Jared Fritz
# Grade Analyzer
# Since I'm used to programming with loops and lists, I liked how I had to figure out the most effective way to code this without using those tools.
#
# I struggled the most with figuring out how to exlude the lowest grade from the calculation without using lists or loops. It was fun to figure out though!
#
# To drop the lowest grade, I used a sum variable and made an if/elif/else chain to test the first grade at the top compared to all other grades, and if the
# first grade isn't the lowest, I compare all other grades with each other since I know the first grade isn't the lowest. Hopefully that makes sense!
#
# 3 things I learned:
# 1. How to sort values without the use of a list
# 2. How to stop the program when the user inputs something unintended
# 3. Formatting the code and adding comments where appropriate to make it more readable

# Welcome!
print("Welcome to the Grade Analyzer!")


# Collect user input
sNameJF = input("Enter whose grades are being calculated: ")
iTest1JF = int(input("Test 1: "))
iTest2JF = int(input("Test 2: "))
iTest3JF = int(input("Test 3: "))
iTest4JF = int(input("Test 4: "))


# Checking input
if iTest1JF < 0 or iTest2JF < 0 or iTest3JF < 0 or iTest4JF < 0:
    print("Test scores must not be less than 0!")
    exit()


# One more input
sDropLowestGradeJF = input("Would you like to drop the lowest grade? (Y or N): ")


# Checking input once more
if sDropLowestGradeJF == "y" or sDropLowestGradeJF == "Y":
# Find the lowest grade and exclude it from the sum
    # 1 is Lowest
    if iTest1JF < iTest2JF and iTest1JF < iTest3JF and iTest1JF < iTest4JF:
        iTestScoreSumJF = iTest2JF + iTest3JF + iTest4JF
    # 2 is lowest
    elif iTest2JF < iTest3JF and iTest2JF < iTest4JF:
        iTestScoreSumJF = iTest1JF + iTest3JF + iTest4JF
    # 3 is lowest
    elif iTest3JF < iTest4JF:
        iTestScoreSumJF = iTest1JF + iTest2JF + iTest4JF
    # 4 is lowest
    else:
        iTestScoreSumJF = iTest1JF + iTest2JF + iTest3JF

    # Calculating Average without the lowest grade
    fAverageGradeJF = iTestScoreSumJF / 3

elif sDropLowestGradeJF == "n" or sDropLowestGradeJF == "N":
    # Calculating Average for all grades
    fAverageGradeJF = (iTest1JF + iTest2JF + iTest3JF + iTest4JF) / 4
    
else:
    print("You must enter either \'Y\' or \'N\'!")
    exit()


# Find letter grade
if fAverageGradeJF > 97.0:
    sLetterGradeJF = 'A+'
elif fAverageGradeJF > 94.0:
    sLetterGradeJF = 'A'
elif fAverageGradeJF > 90.0:
    sLetterGradeJF = 'A-'
elif fAverageGradeJF > 87.0:
    sLetterGradeJF = 'B+'
elif fAverageGradeJF > 84.0:
    sLetterGradeJF = 'B'
elif fAverageGradeJF > 80.0:
    sLetterGradeJF = 'B-'
elif fAverageGradeJF > 77.0:
    sLetterGradeJF = 'C+'
elif fAverageGradeJF > 74.0:
    sLetterGradeJF = 'C'
elif fAverageGradeJF > 70.0:
    sLetterGradeJF = 'C-'
elif fAverageGradeJF > 67.0:
    sLetterGradeJF = 'D+'
elif fAverageGradeJF > 64.0:
    sLetterGradeJF = 'D'
elif fAverageGradeJF > 60.0:
    sLetterGradeJF = 'D-'
else:
    sLetterGradeJF = 'F'


# Final Output!
print(f"{sNameJF}\'s test average is {fAverageGradeJF:.1f} with a Letter Grade of {sLetterGradeJF}")