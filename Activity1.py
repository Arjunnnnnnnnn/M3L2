def total_calc(tip_perc, bill=300):
    tip=(tip_perc/100)*bill
    total_calc=bill+tip
    return total_calc
print("Your bill amount is:", 300)
tip_perc=float(input("Enter percentage of the bill you want to pay as tip: "))
print("Your total bill is: ", total_calc(tip_perc)) 