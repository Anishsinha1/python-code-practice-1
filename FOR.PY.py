print("1. print the multiplication table of 5: ")
print("2. print the multiplication table of 10: ")
print("3. print the multiplication table of 15: ")
print("4. print the multiplication table of 20: ")
print("5. print the multiplication table of 25: ")

choice= int(input("enter the number of choice: "))
if choice==1:
    n=int(input("enter the range:  "))
    for i in range(1,n+1):
     sum =5*i
     print(f"The  Multiply  of {5} * {i}  = {5*i}")
elif choice==2:
    n = int(input("enter the range:  "))
    for i in range(1, n + 1):
        sum = 10 * i
        print(f"The  Multiply  of {10} * {i}  = {10 * i}")
elif choice==3:
    n = int(input("enter the range:  "))
    for i in range(1, n + 1):
        sum = 15 * i
        print(f"The  Multiply  of {15} * {i}  = {15 * i}")
elif choice==4:
    n = int(input("enter the range:  "))
    for i in range(1, n + 1):
        sum = 20 * i
        print(f"The  Multiply  of {20} * {i}  = {20 * i}")
elif choice==5:
    n = int(input("enter the range:  "))
    for i in range(1, n + 1):
        sum = 25 * i
        print(f"The  Multiply  of {25} * {i}  = {25 * i}")
count=0
n1= int (input (" enter the number: "))
while n1<=12:
    count=count+1
    print(count)