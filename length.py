a=" The dog barked at the dog."
print(a.replace("dog","cat"))
b="123-456-7890"
print(b.replace("-","."))
c="python PYTHON pyThon"
print(c.lower().replace("python","snake"))
d="bAnAna"
print(d.lower().replace("a","@",1))
e="i love coding"
print(e.replace(" ", "-"))
text= " apple apple"
print(text.replace("apple", "orange",1))
f="HELLO WORLD"
print(f.lower().replace("world","python"))
g="cheese"
print(g.replace("e","3"))
h="one two three two one "
print(h.replace("two","TWO",1))
i="rain rain go away"
print(i.replace("rain","",1))
tin="cat and Cat and cat "
s=(tin[8:11])
print(s.replace("Cat", "dog"))
jin="i love python coding"
print(jin.replace(" ",""))
yum="hello-world-from-python"
print(yum.replace("-"," "))
a=["orange", "apple", "mango"]
b=["india like this"]
print(b+a)