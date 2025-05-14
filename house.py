house_size1 =eval(input("PLEASE Enter  the size of the house for user 1  : "))
bedroom1 =eval(input("Please Enter  the number of the bedroom for  user 1: "))
price1 =eval(input("Please  Enter  THE price of the house for user 1: "))
house_size2 =eval(input("PLEASE Enter  the size of the house for user 2  : "))
bedroom2 =eval(input("Please Enter  the number of the bedroom for  user 2: "))
price2 =eval(input("Please  Enter  THE price of the house for user2 : "))
house_price1=house_size1*5000
print("THE price of the house for user 1 : ", house_price1)
house_price2=house_size2*5000
print("THE price of the house for user 2: ", house_price2)
Threshold_price=7000000
user1=Threshold_price>=house_price1
user2=Threshold_price>=house_price2

if user1 >= house_price1 and user2>= house_price2:
  print("Both the  user is  paying the threshold price")
else:
    print("Both the  user is not  paying the threshold price")
