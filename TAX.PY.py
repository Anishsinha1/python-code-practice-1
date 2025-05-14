Name=input("Enter the name of employee:")
Salary=int(input("Enter the salary of the employee:"))
if Salary >5000:
    print("tax is applied to 10% tax")
    tax=0.10*Salary
    print("tax is applied to price :" , tax )
else:
    print("No  tax is applied ")
    tax = 0*Salary
    print("tax is applied to price :", tax)
totalamount = Salary -tax
print("Total amount of salary receive by the user  after cutting tax :", totalamount )


