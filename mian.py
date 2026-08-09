# python data types
name = "rohit"
age = 42
marks = 63.5
is_student = True

print(type(name))
print(type(age))
print(type(marks))
print(type(is_student))

# arithmatic operators
n1 = 10
n2 = 5
n3 = 3

print(n1 + n2)
print(n1 - n2)
print(n1 * n2)
print(n1 / n2)
print(type(n1 / n2))

# floor divison - give the quotient
print(n1 // n3)
print(20 // 3)

# modulus operator -gives the remainder
print(n1 % n3)
print(20 % 3)

#exponential operator
print(2 ** 3)
print(2 ** 3)
print(8 ** 3)

#comparision operator 
num1 = 25
num2 = 20

print(num1 == num2)
print(num1 > num2)
print(num1 < num2)
print(num1 >= 20)
print(num2 <= 20)
print(num1 != num2)

#string operator
subject = "Computer Science"

#len(string) count how many characters in the string
print(len(subject))

#string are indexed
print(subject[0])
print([1])

#last character of the string
# sting_var[len(string_var - 1)]
print(subject[len(subject) - 1])

#string concatentation
fname = "Saaras"
lname = "Wakawle"
fullName = fname + " " + lname
print(fullName)

#formatted string - formatted string lets you use variables and compute values inside the string
full_name = f"{fname} {lname}"
print(full_name)

a = 10
b = 20
print(f"the total of {a} and {b} is {a + b}")

#slicing 
print(subject[4:10]) # 4 to 9

# important - string are immutable

print(subject)

# to uppercase
print(subject.upper())

# to lowercase 
print(subject.lower())

print(subject)



