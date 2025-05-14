print("1.print the Character is uppercase Letter")
print("2.print the Character is lower case Letter")
print("3. Print the Character is vowels")
print("4.print the  character is consonant")
choice=input("Enter the choice 1, 2, 3 or 4:")
if choice=="1":
 Char=input("Enter the character: ")
 if Char>="A" and Char <="Z":
    print(f"The {Char} is uppercase")
 else:
    print("Character is mismatch.pls try again")
elif choice=="2":
   Char=input("Enter the character: ")
   if Char>="a" and Char <="z":
    print(f"The {Char} is lowercase")
   else:
    print(" character  is mismatch.pls try again")
elif choice=="3":
    Char=input("Enter the character: ")
    if Char in "AEIOUaeiou":
     print(f"The {Char} is VOWEL")
    else:
     print(" The character is not vowel.pls try again" )
else:
    Char=input("Enter the character: ")
    if Char not in "AEIOUaeiou":
     print("f The {Char} is consonant")
    else:
     print("The character is not consonant.pls try again")

