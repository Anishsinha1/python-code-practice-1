Items=int(input("Enter the number items purchased "))
total=0
#print("The total of price before discount:", number)
for i in range(Items):
    price1=int(input(f"Enter the price of item {i+1}:"))
    total +=price1
print( "Total Price Before Discount",total)
if total>=100:
 price= total- 0.10*total
elif total>=50 and total <=99.99:
     price = total - 0.05 * total
else:
    price = total - 0 *total
print("The total of price after discount:", price)