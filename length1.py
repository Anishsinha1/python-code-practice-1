a="python"
print(len(a))
b=input("enter the number : ")
print(len(b))
c="          hello   "
print(len(c))
e=[" MANGO", "ORANGE", "GAUVA", "GRAPEES"]
print(len(e))
d=input("enter the password : ")
if len(d)>=8:
    print("valid password")
else:
    print("invalid password")
print(len([]))
print(len([[]]))
time="the quick brown fox jumps over the lazy dog"
print(len(time))
list=["apple","banana","kiwi"]
for i in range(len(list)):
    print(len(list[i]))
c=[[1,2],[3,4,5],[6]]
for i in range (len(c)):
 print(len(c[i]))