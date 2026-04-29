# Day 1 - Variables and print

name = "Stevie"
age = 25
height = 5.9
is_learning = True

print("Name:", name)
print("Age:", age)
print("Height:", height)
print("Learning Python", is_learning)
print(type(name))
print(type(age))
print(type(height))
print(type(is_learning))

# Math with variables
x = 10
y = 3
print(x + y)  # add
print(x - y)  # sub
print(x * y)  # Multiply
print(x / y)  # Reg division
print(
    x // y
)  # interger division -the floor division operator // divides the numbers and then rounds down to the nearest whole integer. This means it discards the fractional part of the result.
print(
    x % y
)  # modulo - The % operator is the modulo operator, which returns the remainder of the division.
print(x**y)  # power

# String operations
first = "Jon"
last = "Doe"
Fullname = first + " " + last  # concantination
print(Fullname)
print(len(Fullname))  # length of the string
print(Fullname.upper())
print(Fullname.lower())
print(Fullname.capitalize())

# Combining text and variables
print(f"My name is {Fullname} and I am {age} years old")
print(f"In 10 years I will be {age + 10}.")
