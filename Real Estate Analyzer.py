# Charlie Haynes
# December 6 2026
# Real Estate Analyzer
# Program to calculate property sales statistics and commission.
# Seeing how multiple functions, loops and a list could work together in one program. Testing the program with intentionally incorrect inputs was probably the most entertaining part.
# Organizing the program, indentation, accessing individual values within the list, and figuring out where the nested validation loop belonged.
# A list stores multiple values in a single variable. Values can be added, removed, sorted and accessed using an index. Python starts indexing at zero.
# In the compound interest assignment, a list could store the calculated balance for each month. This would allow the program to access previous monthly balances and perform additional calculations after the loop finishes.



# validates positive numeric input.
def getFloatInput(strPrompt_CH):
    while True:
        try:
            fltSalesPrice_CH = float(input(strPrompt_CH))
            if fltSalesPrice_CH <= 0:
                print("Number Must Be Greater Than Zero.")
            else:
                return fltSalesPrice_CH
        except ValueError:
            print("Please Enter a Number.")


# calculates the median for odd or even list lengths.
def getMedian(lstPrices_CH):
    intCount_CH = len(lstPrices_CH)
    intMiddle_CH = intCount_CH // 2
    if intCount_CH % 2 == 0:
        return (lstPrices_CH[intMiddle_CH - 1] + lstPrices_CH[intMiddle_CH]) / 2
    else:
        return lstPrices_CH[intMiddle_CH]

# collects property sales values.
def main():
    lstPrices_CH = []
    while True:
        fltSalesPrice_CH = getFloatInput("Enter property sales value: ")
        lstPrices_CH.append(fltSalesPrice_CH)
        strContinue_CH = input("Enter another property? (Y/N): ")
        while strContinue_CH.lower() != "y" and strContinue_CH.lower() != "n":
            print("Please enter Y or N.")
            strContinue_CH = input("Enter another property? (Y/N): ")
        if strContinue_CH.lower() == "n":
            break
# Sorting and calculating sales statistics.
    lstPrices_CH.sort()
    fltMin_CH = min(lstPrices_CH)
    fltMax_CH = max(lstPrices_CH)
    fltTotal_CH = sum(lstPrices_CH)
    fltAverage_CH = fltTotal_CH / len(lstPrices_CH)
    fltMedian_CH = getMedian(lstPrices_CH)
    fltCommission_CH = fltTotal_CH * 0.03
    for intIndex_CH in range(len(lstPrices_CH)):
        print(f"Property {intIndex_CH + 1}: ${lstPrices_CH[intIndex_CH]:12,.2f}")

# Displaying the individual properties and summary results.
    print(f"Minimum:    ${fltMin_CH:12,.2f}")
    print(f"Maximum:    ${fltMax_CH:12,.2f}")
    print(f"Total:      ${fltTotal_CH:12,.2f}")
    print(f"Average:    ${fltAverage_CH:12,.2f}")
    print(f"Median:     ${fltMedian_CH:12,.2f}")
    print(f"Commission: ${fltCommission_CH:12,.2f}")


main()
