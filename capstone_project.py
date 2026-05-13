# Jared Fritz
# Capstone Project - Banking System
# I liked tying together all of the functions I made with the main function (the main menu). I also like figuring out how to use global
# variables effeciently since this is the first project I've used them on!
#
# What I struggled with the most was mostly tiny mistakes causing issues that I spent a lot of time looking for! I have to be careful what I type!
#
# While I came into this class with some coding knowledge already, I wasn't familiar with Python and this class helped me learned the ins and outs of how it works!
# Each assignment went over one fundamental of Python and it helped build up my skillset by letting me play around with each feature, while also producing
# a tangable result. Although it isn't much of a portfolio at the moment, I appreciate being given the environment to begin building it in my programming journey.
# I am confident that this strong foundation of Python basics will carry me forward in future learning, and hopefully I will enjoy it as much as I did learning in this class!

#Creating these as global variables since pretty much every function needs them!
fBalanceJF = 0.0
lTransactionHistoryJF = []

#Main Function
def main ():
    print("Welcome to Jared Fritz's Banking System!")
    sMenuJF = ("1. Deposit Money\n" +
               "2. Withdraw Money\n" +
               "3. Check Balance\n" +
               "4. View Transaction History\n" +
               "5. Calculate and Apply Interest\n" +
               "6. Exit")
    
    sInputJF = 0

    while(sInputJF != '6'):
        print(sMenuJF)
        sInputJF = input("Choose an option (1-6): ")

        if sInputJF == '1':
            print(deposit())
        elif sInputJF == '2':
            print(withdraw())
        elif sInputJF == '3':
            print(checkBalance())
        elif sInputJF == '4':
            print(transactionHistory())
        elif sInputJF == '5':
            print(interestApplication())
    
    produceStatement()


#Other Functions
def promptForInput(_sPromptJF):
    while(True):
        try:
            sOutputJF = float(input(_sPromptJF))
        except ValueError:
            print("Enter a valid number!")
            continue

        if sOutputJF > 0.0:
            return sOutputJF 
        else:
            print("Enter a number that is greater than 0!")


def deposit():
    global fBalanceJF
    global lTransactionHistoryJF

    fInputJF = promptForInput("Enter deposit amount: ")

    fBalanceJF += fInputJF
    lTransactionHistoryJF.append(f"Deposited: +${fInputJF:,.2f}")

    return f"Deposit successful! New balance: ${fBalanceJF:,.2f}"


def withdraw():
    global fBalanceJF
    global lTransactionHistoryJF

    while(True):
        fInputJF = promptForInput("Enter withdraw amount: ")
        if (fBalanceJF - fInputJF) >= 0.0:
            break
        else:
            print("Insufficient funds!")


    fBalanceJF -= fInputJF
    lTransactionHistoryJF.append(f"Withdrew:  -${fInputJF:,.2f}")

    return f"Withdraw successful! New balance: ${fBalanceJF:,.2f}"


def checkBalance():
    return f"Your current balance is ${fBalanceJF:,.2f}"


def transactionHistory():
    global lTransactionHistoryJF

    sOutputJF = "Transaction History:\n+----------------------------------------+\n"

    for i in lTransactionHistoryJF:
        sOutputJF += "| "
        sOutputJF += i
        for j in range(39-len(i)):
            sOutputJF += " "
        sOutputJF += "|\n"

    sOutputJF += "+----------------------------------------+"

    return sOutputJF


def interestApplication():
    global fBalanceJF
    global lTransactionHistoryJF

    if fBalanceJF == 0.0:
        return "Balance is $0.00 and no interest will be calculated."
    
    fInputJF = promptForInput("Enter interest rate: ")
    fInterestJF = fBalanceJF * (fInputJF / 100 / 12)

    fBalanceJF += fInterestJF
    lTransactionHistoryJF.append(f"Interest:  +${fInterestJF:,.2f}")

    return f"Interest applied: ${fInterestJF:,.2f}! New balance: ${fBalanceJF:,.2f}"


def produceStatement():
    if len(lTransactionHistoryJF) == 0:
        sOutputJF = ("Jared Fritz's Banking System!\n" +
                     "Number of transactions: 0\n" +
                     "Ending balance: $0.00")
    else:
        sOutputJF = ("Jared Fritz's Banking System\n" +
                     transactionHistory() + "\n" +
                     f"Number of transactions: {len(lTransactionHistoryJF)}\n" +
                     f"Ending balance: ${fBalanceJF:,.2f}")

    try:
        hdlOutputJF = open("jfBankStatements.txt", "w")
        hdlOutputJF.write(sOutputJF)
        hdlOutputJF.close()
        print("Thank you for using the banking system. Statement Generated. Goodbye!")
    except:
        print("Error occurred while saving statement.")

#Run the program
main()