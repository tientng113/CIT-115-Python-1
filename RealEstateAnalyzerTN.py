# Name: Tien Nguyen
# Assignment: Real Estate with Lists
# Reflection:
#
# 1. What did you like about this assignment?
#
# I liked this assignment because I learned how to use
# a list to store multiple property sales values. I also
# enjoyed calculating the minimum, maximum, total, average,
# median, and commission from the sales data.
#
# 2. What did you struggle with?
#
# The hardest part for me was calculating the median because
# the formula is different depending on whether the list
# contains an odd or even number of values. I also had to
# make sure that the list was sorted correctly before
# calculating the median.
#
# 3. What is a list?
#
# A list is a collection that allows me to store multiple
# values in one variable. I can add, remove, change, and
# sort the values in a list. Lists help me organize data
# and make calculations easier.
#
# 4. How could you use a list in a previous assignment?
#
# In my previous Paint Job assignment, I could use a list
# to store painting costs for different customers. This
# would allow me to calculate the total and average cost
# of multiple painting jobs without creating a separate
# variable for each customer.


# Ask for a positive sales value and validate the input.
def getFloatInput(sPromptTN):
    while True:
        try:
            fValueTN = float(input(sPromptTN))
            if fValueTN > 0:
                return fValueTN
            else:
                print("Input a number that is greater than 0.")
        except ValueError:
            print("Input a number that is greater than 0.")


# Calculate the median of a sorted list.
def getMedian(lstSalesTN):
    iCountTN = len(lstSalesTN)
    iMiddleTN = iCountTN // 2

    if iCountTN % 2 == 1:
        fMedianTN = lstSalesTN[iMiddleTN]
    else:
        fMedianTN = (lstSalesTN[iMiddleTN - 1] + lstSalesTN[iMiddleTN]) / 2

    return fMedianTN


def main():
    # Store property sales in a list.
    lstSalesTN = []
    sAnotherTN = "Y"

    while sAnotherTN == "Y":
        fSalesTN = getFloatInput("Enter property sales value: ")
        lstSalesTN.append(fSalesTN)

        sAnotherTN = input("Enter another value Y or N: ").upper()

        while sAnotherTN != "Y" and sAnotherTN != "N":
            sAnotherTN = input("Enter another value Y or N: ").upper()

    # Sort and display every sales value.
    lstSalesTN.sort()
    print()

    for iIndexTN in range(len(lstSalesTN)):
        print(f"{'Property ' + str(iIndexTN + 1):<12}$ {lstSalesTN[iIndexTN]:>15,.2f}")

    # Calculate the sales statistics.
    fMinTN = min(lstSalesTN)
    fMaxTN = max(lstSalesTN)
    fTotalTN = sum(lstSalesTN)
    fAverageTN = fTotalTN / len(lstSalesTN)
    fMedianTN = getMedian(lstSalesTN)
    fCommissionTN = fTotalTN * 0.03

    print(f"{'Minimum:':<12}$ {fMinTN:>15,.2f}")
    print(f"{'Maximum:':<12}$ {fMaxTN:>15,.2f}")
    print(f"{'Total:':<12}$ {fTotalTN:>15,.2f}")
    print(f"{'Average:':<12}$ {fAverageTN:>15,.2f}")
    print(f"{'Median:':<12}$ {fMedianTN:>15,.2f}")
    print(f"{'Commission:':<12}$ {fCommissionTN:>15,.2f}")


main()
