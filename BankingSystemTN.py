# Name: Tien Nguyen
# Assignment: Final Project - Banking System
# Reflection:
#
# 1. What did you like about this assignment?
#
# What I liked most about this assignment was creating a banking
# system that has practical uses in everyday life. I enjoyed
# creating different functions that allow users to deposit money,
# withdraw money, check their balance, calculate interest, and
# view their transaction history. I also liked that the program
# automatically creates a bank statement when the user exits.
# It was interesting to see how different parts of my code worked
# together to create a complete program.
#
# 2. What did you struggle with?
#
# The most difficult part for me was making sure that the account
# balance was updated correctly after each transaction. I also
# struggled with handling invalid inputs, such as negative numbers
# and letters. Another challenge was preventing users from
# withdrawing more money than they had in their accounts.
# Formatting the transaction history and saving it to a text
# file were also challenging. These problems helped me understand
# the importance of checking and testing my code carefully.
#
# 3. What did you learn this semester, and how did previous
# coding assignments prepare you for this project?
#
# This semester, I learned how to write Python programs using
# variables, conditional statements, loops, functions, lists,
# and file handling. Earlier assignments helped me understand
# how to receive user input and perform mathematical calculations.
# The loop assignments prepared me to create a menu that repeats
# until the user chooses to exit. The function assignments helped
# me divide my banking system into smaller and more organized
# sections. Learning about lists helped me store and display
# transaction history. Previous assignments involving files helped
# me create and save a bank statement. I also learned how to
# handle errors and prevent invalid inputs from causing problems.
# Before taking this course, I did not feel very confident
# writing Python programs. After completing this final project,
# I have a better understanding of programming and how to apply
# my knowledge to practical situations.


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
