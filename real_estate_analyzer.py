# Jared Fritz
# Reak Estate Analyzer
# I liked figuring out how to use the for loops to get data from the lists. I was playing around with for loops more than I had in other projects!
#
# What I struggled with the most was formatting the text. Even though I knew how to do it just fine, it was a little tedius.
#
# A list is a group of values that you can change and swap around at will.
#
# Lists could actually have been used in the grade analyzer to contain all of the grades without having to make multiple variables.

#Main function!!!
def main():
    lSalesValuesJF = []

    while(True):
        lSalesValuesJF.append(getFloatInput("Enter property sales value: "))
        
        if isRepeating("Enter another value? [Y or N]: "):
            continue
        else:
            break
    
    lSalesValuesJF.sort()
    
    for i in range(len(lSalesValuesJF)):
        print("Property " + str(i + 1) + f": ${lSalesValuesJF[i]:,.2f}")
    
    fMinimumJF = lSalesValuesJF[0]
    fMaximumJF = lSalesValuesJF[-1]
    fTotalJF = 0
    for i in lSalesValuesJF:
        fTotalJF += i
    fAverageJF = fTotalJF / len(lSalesValuesJF)
    fMedianJF = getMedian(lSalesValuesJF)
    fCommissionJF = fTotalJF * 0.03

    sOutputJF = (f"Minimum:    ${fMinimumJF:,.2f}" + '\n' +
                 f"Maximum:    ${fMaximumJF:,.2f}" + '\n' +
                 f"Total:      ${fTotalJF:,.2f}" + '\n' +
                 f"Average:    ${fAverageJF:,.2f}" + '\n' +
                 f"Median:     ${fMedianJF:,.2f}" + '\n' +
                 f"Commission: ${fCommissionJF:,.2f}")

    print(sOutputJF)



#Functions
def getFloatInput(_sPromptJF):
    while(True):
        try:
            _sOutputJF = float(input(_sPromptJF))
        except ValueError:
            print("Enter a valid number!")
            continue

        if _sOutputJF > 0.0:
            return _sOutputJF 
        else:
            print("Input a number that isn't 0 or less!")


#I added this function in to make the main function look cleaner. I know it wasn't part of the instructions!
def isRepeating(_sPromptJF):
    while(True):
        _sOutputJF = input(_sPromptJF)

        if _sOutputJF == 'Y' or _sOutputJF == 'y':
            return True
        elif _sOutputJF == 'N' or _sOutputJF == 'n':
            return False
        else:
            print("Enter Y or N!")


def getMedian(_lListJF):
    if len(_lListJF)%2 == 0:
        return (_lListJF[len(_lListJF)//2] + _lListJF[(len(_lListJF)//2)-1]) / 2
    else:
        return _lListJF[len(_lListJF)//2]


#Run the program
main()