#Ethan Aiello
#11/10/2024

from decimal import Decimal
from decimal import ROUND_HALF_UP
import locale as lc #import the currency module

lc.setlocale(lc.LC_ALL, "us")

# display a title
print("Intrest Calculator - Ethan Aiello")
print()

choice = "y"
while choice == "y":

    #get user entry
    loan_amount = Decimal(input("Enter loan amount: "))
    intrest_rate = Decimal(input("Enter intrest rate: "))
    print()

    #calculate intrest amount
    intrest_amount = Decimal(loan_amount * (intrest_rate / 100))
    intrest_amount = intrest_amount.quantize(Decimal("1.00"), ROUND_HALF_UP)

    #currency formatting
    loan_amount = lc.currency(loan_amount, grouping=True)
    intrest_amount = lc.currency(intrest_amount, grouping=True)
    intrest_rate = intrest_rate.quantize(Decimal("1.000"))

    print(f"Loan amount:         {loan_amount:>10}")
    print(f"Intrest rate:        {intrest_rate:10,}%")
    print(f"Intrest amount:       {intrest_amount:>10}")
    print()

    choice = input("Continue? (y/n): ")    
    print()

print("Bye!")
