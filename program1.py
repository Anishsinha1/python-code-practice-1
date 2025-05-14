a=[85, 92, 88, 74, 63, 95, 70, 68, 82,67, 99, 73]
for i in a:
    if i >= 90 and i <= 100:
     print(f"{i}:  The grade of the student is A" )
    elif i>=80 and i<=89:
     print(f"{i}:  The grade of the student  is B")
    elif i>=70 and i<=79:
     print(f"{i}:  The grade of the student is C")
    elif i>=60 and i<=69:
      print(f"{i}: The grade of the student is D")
    else:
        print("Failed in the examination")

