print("1.print the even number")
print("2.print the odd number")
choice=int(input("Enter the choice 1 or 2  :  "))
if choice==1:
  num1=int(input("enter the number: "))
  if num1%2==0:
     print(f" {num1} is even")
  else:
    print("Number is not match. pls try again.")
else:
    num2 = int(input("enter the number: "))
    if num2%2!=0:
        print(f" {num2} is odd")
    else:
        print("number is not match. pls try again.")

