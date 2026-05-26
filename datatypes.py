a = 10
print("type of a: ", type(a))
b = 3.6
print("type of a: ", type(b))
c = "Hello"
print("type of a: ", type(c))
d = True
print("type of a: ", type(a))

name = "Penguin"
age = 15
is_student = True
weight = 38.5

print("Name:", name)
print("Data type of name is:", type(name))
print("Name:", age)
print("Data type of age is:", type(age))
print("Is a student?", is_student)
print("Data type of is_student is:", type(is_student))
print("Weight:", weight)
print("Data type of weight is:", type(weight))

age = str(age)
print(age)
print("Data type of age is:", type(age))
weight = str(weight)
print(weight)
print("Data type of weight is:", type(age))
weight = str(is_student)
print(is_student)
print("Data type of weight is:", type(age))


name = input("Enter your name:")
print(f"Hello, {name}.\nWelcome to Codingal")

str1 = 'Hello'
str2 = ' World!'

print('str1 + str2 =',str1 + str2)

Str = "string"

print(Str[3:])
print(Str[0:1])
print(Str[-1])

print(Str.upper())
print(Str.lower())

str_input = input("Enter a string ")
StrReversed = str_input[::-1]
str_input = StrReversed

print(f"The reversed input is: {StrReversed}")