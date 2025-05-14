print("1.print of addition of  number ")
print("2.print of subtraction of  number ")
print("3.print of multiplication of  number ")
print("4.print of division  of  number ")
choice=int(input("enter the choice : "))
def add():
 if choice==1:
     r = int(input("enter the range :"))
     n = int(input("enter the number of Addition  table "))
     for i in range(r+1):
         e =i+n
         print(f"{i}+{n} ={e}")
 elif choice==2:
     r = int(input("enter the range :"))
     n = int(input("enter the number of subtraction  table : "))
     for i in range(r + 1):
         e =i-n
         print(f"{i}-{n} ={e}")
 elif choice==3:
     r=int(input("enter the range :"))
     n=int(input("enter the number of multiplication table "))
     for i in range(r+1):
       e=n*i
       print(f"{n}*{i} ={e}")
 elif choice==4:
     r = int(input("enter the range :"))
     n = int(input("enter the number of division table "))
     for i in range(r + 1):
         e = i/n
         print(f"{i}/{n} ={e}")
add()