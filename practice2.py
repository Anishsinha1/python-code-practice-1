print("1.what is index[] of letter O in the string hello?")
print("2.what is index[] of letter N in the banana  starting from index 2 ?")
print("3.in the list of 1.red 2.green 3.blue,4. green, find the index of word green")
print("4.Ask the user to enter a sentence  and find the index of the first space")
print("5.given number 10,20,30,20,40  and find the index of the second occurrence of 20")
print("6. Find the index of fun in the string "'python is a fun to learn'" ")
print("7. In the tuple (a,b,c,a),find the index of letter a after index[1] ")
print("8. Find the index of character l in the word hello starting from index 3 ")
print("9. write a program that returns the index of a letter input by the user in the word developer ?")
choice=input("enter your choice  :  ")
if choice=="1":
    a="hello"
    print(a.index("o"))
elif choice=="2":
    b="banana"
    print(b.index("n",2))
elif choice=="3":
    c=["red","green", "blue","green"]
    print(c.index("green"))
elif choice=="4":
    d=input("Enter a sentence: ")
    print(d.index(" "))
elif choice=="5":
   e=["10","20","30","20","40"]
   print(e.index("20",2))
elif choice=="6":
    f="python is fun to learn"
    print(f.index("fun"))
elif choice=="7":
    g=("a","b","c","a")
    print(g.index("a",1))
elif choice=="8":
    h="hello"
    print(h.index("l",3))
elif choice=="9":
    i=input("enter the word")
    letter="developer"
    if letter in i:

        print("letter is found in the word")
        print(letter.index(i))
    else:
        print("letter is not found in word")
else:
    print("invalid option")

