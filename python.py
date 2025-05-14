text="HELLO"
print("1. Extract  all character in the  string ")
print("2. Extract The first 3 character of the string")
print("3. find the Last 3  character of string")
print("4. find the reverse   of the  string")
print("5. find the  middle  part of   string")
print("6. find the  remove  first and last character of string")
print("7. find the  every  second  character of string")
print("8. find the  character from  position  2 to 5")
print("9. Extract  all character of the  string  using negative index")

choice=input("Enter the choice : ")
if choice=="1":
   print(f" The first   character of  string is :" ,  text[0])
   print(f" The second  character of  string is :" ,  text[1])
   print(f" The third   character of  string is :" ,  text[2])
   print(f" The fourth  character of  string is :" ,  text[3])
   print(f" The last    character of  string is :" ,  text[4])
elif choice=="2":
    print(f" The first 3 character of string is :" ,  text[0:3])
elif choice=="3":
   print(f" The Last 3  character of string is :" ,  text[-3:])
elif choice=="4":
   print(f" The reverse character of string is :" ,  text[::-1])
elif choice=="5":
   print(f" The Extract middle part of  character  is :" ,  text[1:4])
elif choice=="6":
   print(f" The remove first and last   character  is :" ,  text[1:-1])
elif choice=="7":
  print(f" The extract every second    character  is :" ,  text[::2])
elif choice=="8":
  print(f" The extract character from position 2 to 5   is :" ,  text[1:5])
elif choice=="9":
 print(f" The first   character of  string ( negative index) is :" ,  text[-5])
 print(f" The second  character of  string ( negative index) is :" ,  text[-4])
 print(f" The third   character of  string ( negative index) is :" ,  text[-3])
 print(f" The fourth  character of  string ( negative index) is :" ,  text[-2])
 print(f" The last    character of  string ( negative index) is :" ,  text[-1])
