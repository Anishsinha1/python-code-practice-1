#number=int(input("Enter the credit card amount "))
#if number>1000:
    #print("the credit limit has exceeds , it will takes charges:")
#else:
    #print("the credit limit has not exceeds , it will not takes charges:")

#-------------------------------------------------------------------------------------------------#
#program 2:
Item=int(input("Enter the number of items user purchased: "   ))
Quantity=int(input("Enter the number of quantity user purchased: "   ))
amt = Item* Quantity
print("Total  amount user purchased : " , amt )
if amt >=1000:
    print("Discount is applied to the total amount")
    discount= 0.10*amt
    print("Discount received by users : ", discount)
else:
    print("Discount is not  applied to the total amount")
    discount = 0 * amt
    print("Discount not  received by user: ", discount)
Totalamt=amt-discount
print("Total  amount of price after discount  : ",Totalamt  )

