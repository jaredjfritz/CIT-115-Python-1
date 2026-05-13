# Jared Fritz
# Paint Job Estimater
# I liked how neat the functions made the program look!
#
# I struggled most with managing all of the different variables in this project! I used an underscore to differentiate my functions variables
# from the rest of the variables.
#
# Functions are basically a block of code that you can call in any other place in your program. It's really good for reducing redundant code!
#
# 2 reasons why you should use functions:
# 1. Functions make the source code more readable.
# 2. Functions make it easier to repeat code in different parts of the program.

import math


# Main Function
def main():
   # Getting user input
    fSquareFeetJF = getFloatInput("Enter how many square feet the wall has: ")
    fPaintPriceJF = getFloatInput("Enter the price of the paint per gallon: ")
    fFeetPerGallonJF = getFloatInput("Enter how many feet of the wall a gallon of paint covers: ")
    fLaborHoursPerGallonJF = getFloatInput("Enter how many hours does it take to paint per gallon of paint:")
    fLaborCostPerHourJF = getFloatInput("Enter the cost of labor per hour: ")
    sJobLocationJF = input("Enter which state will this job take place in: ")
    sLastNameJF = input("Enter customer's last name: ")

    # Using functions to calculate
    iTotalGallonsJF = getGallonsOfPaint(fSquareFeetJF, fFeetPerGallonJF)
    fTotalLaborHoursJF = getLaborHours(fLaborHoursPerGallonJF, iTotalGallonsJF)
    fTotalLaborCostJF = getLaborCost(fLaborCostPerHourJF, fTotalLaborHoursJF)
    fTotalPaintCostJF = getPaintCost(fPaintPriceJF, iTotalGallonsJF)
    fSalesTaxJF = (fTotalLaborCostJF + fTotalPaintCostJF) * getSalesTax(sJobLocationJF)
    fTotalCostJF = fTotalLaborCostJF + fTotalPaintCostJF + fSalesTaxJF

    # Display and write to file!
    showCostEstimate(iTotalGallonsJF, fTotalPaintCostJF, fTotalLaborHoursJF, fTotalLaborCostJF, fSalesTaxJF, fTotalCostJF, sLastNameJF)



# Functions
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

def getGallonsOfPaint(_fSquareFeetJF, _fFeetPerGallonJF):
    return math.ceil(_fSquareFeetJF / _fFeetPerGallonJF)

def getLaborHours(_fLaborHoursPerGallonJF, _iTotalGallonsJF):
    return _fLaborHoursPerGallonJF * _iTotalGallonsJF

def getLaborCost(_fLaborCostPerHourJF, _fTotalLaborHoursJF):
    return _fLaborCostPerHourJF * _fTotalLaborHoursJF

def getPaintCost(_fPaintPriceJF, _iTotalGallonsJF):
    return _fPaintPriceJF * _iTotalGallonsJF

def getSalesTax(_sJobLocationJF):
    if _sJobLocationJF == "CT":
        return 0.06
    elif _sJobLocationJF == "MA":
        return 0.0625
    elif _sJobLocationJF == "ME":
        return 0.085
    elif _sJobLocationJF == "NH":
        return 0.0
    elif _sJobLocationJF == "RI":
        return 0.07
    elif _sJobLocationJF == "VT":
        return 0.06
    else:
        return 0.0

def showCostEstimate(_iTotalGallonsJF, _fTotalPaintCostJF, _fTotalLaborHoursJF, _fTotalLaborCostJF, _fSalesTaxJF, _fTotalCostJF, _sLastNameJF):
    _fileJF = open(_sLastNameJF + "_PaintJobOutput.txt", "w")

    print(f"Gallons of Paint: {_iTotalGallonsJF}")
    _fileJF.write(f"Gallons of Paint: {_iTotalGallonsJF}")

    print(f"Hours of Labor: {_fTotalLaborHoursJF:.1f}")
    _fileJF.write(f"Hours of Labor: {_fTotalLaborHoursJF:.1f}")

    print(f"Paint Cost: ${_fTotalPaintCostJF:,.2f}")
    _fileJF.write(f"Paint Cost: ${_fTotalPaintCostJF:,.2f}")

    print(f"Labor Cost: ${_fTotalLaborCostJF:,.2f}")
    _fileJF.write(f"Labor Cost: ${_fTotalLaborCostJF:,.2f}")

    print(f"Sales Tax: ${_fSalesTaxJF:,.2f}")
    _fileJF.write(f"Sales Tax: ${_fSalesTaxJF:,.2f}")

    print(f"Total Cost: ${_fTotalCostJF:,.2f}")
    _fileJF.write(f"Total Cost: ${_fTotalCostJF:,.2f}")

    print(_sLastNameJF + "_PaintJobOutput.txt has been created!")

main()