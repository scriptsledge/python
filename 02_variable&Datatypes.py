# variables - Names bound to values stored in memory.
a = 2
b = 1
for i in range(1,11):
    print(a, "X", i, "=", a * i)

# datatypes - Categories that define the kind of value an object holds and the operations that apply to it.
if (a < 3):
    print(int(True))

# list
fruits = [2, "apple", "banana", "khana"]
print(fruits)
fruits[0] = "grapes"
fruits[3] = "coconut"
print(fruits)
print(type("2.O"))

# tuple
locations = ("aasharam", "karond")
print(locations)
# locations[0] = "lalghati"
print(locations)

# dictionary
contacts = {"Asmit" : "9324672394", "Rai" : "230947234"}
print(contacts["Rai"])
print(contacts.keys())

# set
colors = {"blue", "red", "green", "red", "black"}
print(len(colors))
print(list(colors)[0], " ", list(colors)[3])

# nonetype
print(None)
print(type(None))
if (None):
    print("None exist!!")

def greet():
    print("Hello!")

result = greet()
print(result)   # None

# bytes/ bytearray
# From a string (must encode to bytes)
b = b"hello"          # literal bytes
print(b)              # b'hello'

b2 = "hello".encode("utf-8")
print(b2)             # b'hello'

# From a list of integers (0–255)
b3 = bytes([65, 66, 67])
print(b3)             # b'ABC'

# complex
c1 = 4 + 5j
print(type(c1))
c2 = complex(2, -4)
print(c2)
print(c2.real)

# char/ str
p1 = 'c' # python simply recognises char as str of len 1
print(type(p1), " ", p1)
s1 = "Aasssmiiiiit"
print(s1[7])

# Questions
# Write a script to print a multi-line poem or quote.
# Create three variables: a name string, an age integer, and a height float. Print them in one line.