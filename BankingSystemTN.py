# Name: Tien Nguyen
# Assignment: Real Estate with Lists
# Reflection:
#
# 1. What did you like about this assignment?
# I liked this assignment because I learned how to store
# multiple property sales values in one list and calculate
# the minimum, maximum, total, average, median, and commission.
#
# 2. What did you struggle with?
# The hardest part for me was calculating the median when
# the list contained an odd or even number of values.
# I also had to make sure the list was sorted correctly.
#
# 3. What is a list and how does it work?
# A list is a collection that stores multiple values in one
# variable. Each value has an index that starts from zero.
# I can add values using append(), access values by their
# index, and use sort() to arrange them in order.
#
# 4. Give an example of how a list could be used in one
# of your previous projects.
# In my previous Paint Job assignment, I could use a list
# to store painting costs for different customers. I could
# then calculate the total and average cost of all painting
# jobs without creating separate variables for each customer.


# Get a valid positive number from the user.
def PromptForInput(sPromptTN):
    while True:
        try:
            fAmountTN = float(input(sPromptTN))
            if fAmountTN > 0 and fAmountTN < float("inf"):
                return fAmountTN
            else:
                print("Enter a number that is > 0.")
        except ValueError:
            print("Enter a number that is > 0.")


# Add money to the account and record the deposit.
def Deposit(fBalanceTN, lstHistoryTN):
    fDepositTN = PromptForInput("Enter deposit amount: ")
    fBalanceTN = fBalanceTN + fDepositTN

    lstHistoryTN.append(f"| {'Deposited:':<18}$ {fDepositTN:>15,.2f}              |")
    print(f"Deposit successful! New balance: $ {fBalanceTN:,.2f}")

    return fBalanceTN


# Withdraw money if sufficient funds are available.
def Withdraw(fBalanceTN, lstHistoryTN):
    fWithdrawTN = PromptForInput("Enter withdrawal amount: ")

    if fWithdrawTN > fBalanceTN:
        print("Insufficient funds.")
    else:
        fBalanceTN = fBalanceTN - fWithdrawTN
        lstHistoryTN.append(f"| {'Withdrew:':<18}$ {fWithdrawTN:>15,.2f}              |")
        print(f"Withdrawal successful! New balance: $ {fBalanceTN:,.2f}")

    return fBalanceTN


# Show the current balance.
def CheckBalance(fBalanceTN):
    print(f"Your current balance is: $ {fBalanceTN:,.2f}")


# Display all recorded transactions inside a box.
def TransactionHistory(lstHistoryTN):
    print("Transaction History:")

    if len(lstHistoryTN) == 0:
        print("No transactions.")
    else:
        print("+" + "-" * 50 + "+")
        for sTransactionTN in lstHistoryTN:
            print(sTransactionTN)
        print("+" + "-" * 50 + "+")


# Calculate monthly interest and add it to the account.
def InterestApplication(fBalanceTN, lstHistoryTN):
    if fBalanceTN == 0:
        print("Balance is 0. No interest will be calculated.")
    else:
        fRateTN = PromptForInput("Enter annual interest rate (%): ")
        fInterestTN = fBalanceTN * (fRateTN / 100 / 12)
        fBalanceTN = fBalanceTN + fInterestTN

        lstHistoryTN.append(f"| {'Interest:':<18}$ {fInterestTN:>15,.2f}              |")
        print(f"Interest applied: $ {fInterestTN:,.2f} ! New balance: $ {fBalanceTN:,.2f}")

    return fBalanceTN


# Save the transaction history to a text file before exiting.
def ProduceStatement(fBalanceTN, lstHistoryTN):
    oFileTN = open("tnBankStatements.txt", "w")

    oFileTN.write("Tien Nguyen's Python Mini Banking System\n")

    if len(lstHistoryTN) > 0:
        oFileTN.write("Transaction History:\n")
        oFileTN.write("+" + "-" * 50 + "+\n")

        for sTransactionTN in lstHistoryTN:
            oFileTN.write(sTransactionTN + "\n")

        oFileTN.write("+" + "-" * 50 + "+\n")

    oFileTN.write(f"Number of transactions: {len(lstHistoryTN)}\n")
    oFileTN.write(f"Ending Balance: $ {fBalanceTN:,.2f}\n")
    oFileTN.close()

    print("Thank you for using the banking system. Statement generated successfully. Goodbye!")


# Control the menu and keep track of the account.
def main():
    fBalanceTN = 0.0
    lstHistoryTN = []
    sOptionTN = ""

    print("Welcome to Tien Nguyen's Python Mini Banking System")

    while sOptionTN != "6":
        print()
        print("1. Deposit Money")
        print("2. Withdraw Money")
        print("3. Check Balance")
        print("4. View Transaction History")
        print("5. Calculate and Apply Interest")
        print("6. Exit")

        sOptionTN = input("Choose an option (1-6): ")

        if sOptionTN == "1":
            fBalanceTN = Deposit(fBalanceTN, lstHistoryTN)
        elif sOptionTN == "2":
            fBalanceTN = Withdraw(fBalanceTN, lstHistoryTN)
        elif sOptionTN == "3":
            CheckBalance(fBalanceTN)
        elif sOptionTN == "4":
            TransactionHistory(lstHistoryTN)
        elif sOptionTN == "5":
            fBalanceTN = InterestApplication(fBalanceTN, lstHistoryTN)
        elif sOptionTN == "6":
            ProduceStatement(fBalanceTN, lstHistoryTN)
        else:
            print("Invalid option. Please enter a number from 1 to 6.")


main()
