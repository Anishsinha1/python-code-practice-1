current_price =eval(input("Please the current  price:  "))
new_price=0.10*current_price+current_price
print(f"The value of new_price : ",  new_price)

budget_price =float(input("Please enter  the  budget  price: "))

if budget_price >= new_price  :
  print("The budget_price  is greater than the new_price ")
else:
    print("The budget_price  is lesser than the new_price ")