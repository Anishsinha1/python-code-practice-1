print("1.Enter the multiplication 0f 5")
print("2.Enter the multiplication 0f 10")
print("3.Enter the multiplication 0f 15")
print("4.Enter the multiplication 0f 20")
choice=int(input("Enter the choice : "))
if choice==1:
    number=int(input("enter the range  : "))
    count=0
    while count <= number:
        sum = count* 5
        print(f" Multiply of 5 * {count} is:", sum)
        count +=1
elif choice==2:
    number = int(input("enter the number: "))
    count = 0
    while count <= number:
        sum = count * 10
        print(f" Multiply of 10 * {count} is:", sum)
        count += 1
elif choice==3:
    number = int(input("enter the number: "))
    count = 0
    while count <= number:
        sum = count * 15
        print(f" Multiply of  15 * {count} is:", sum)
        count += 1
elif choice==4:
    number = int(input("enter the number: "))
    count = 0
    while count <= number:
        sum = count * 20
        print(f" Multiply of 20 * {count} is:", sum)
        count += 1
