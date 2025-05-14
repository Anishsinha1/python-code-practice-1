GrossSAL =eval(input("Please Enter THE Gross sal: "))
year=eval(input("Please Enter THE year of service: "))
if year>=5:
    bonus=.08*GrossSAL
    print("Bonus OF The Employee :", bonus)
else:
    bonus = 0*GrossSAL
    print("Bonus OF The Employee :", bonus)
Deduction =.12*GrossSAL
print("The Deduction  of employee:", Deduction )
Net_salary=GrossSAL+bonus -Deduction
print("The net salaries of :", Net_salary )