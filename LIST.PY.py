print("1. Average exam score")
print("2. highest  exam score")
print("3. lowest  exam score")
print("4. number of student who pass  exam")
print("5. number of student who fail exam")
choice=input("enter the choice 1-5: ")
exam = [85, 92, 78, 90, 88, 95, 82, 79, 87, 91]
def num():
 if choice=="1":
    print(f" The average of exam score : " , sum(exam)/ len (exam))
 elif choice=="2":
    print(f" The highest marks  of exam score : " , max(exam))
 elif choice=="3":
    print(f" The lowest marks of exam score : " , min(exam))
 elif choice=="4":

  count=0
  for i in exam:
   if i > 78:
    count += 1
  print(f" The number of student passed in the   exam  : " , count)
 elif choice=="5":

  count = 0
  for i in exam:
    if i <= 85:
     count += 1
  print(f" The number of student failed in the   exam  : " , count)
num()



