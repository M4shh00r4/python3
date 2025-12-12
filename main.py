# how to take a single input
name = input ("Enter a number:")
print(name)
print(type(name))

num1 = int(input()) # type of casting
num2 = int(input())
print(f"Sum of {num1} and {num2} is = {num1+num2}")

#how to take multiple inputs in 1 line
a,b = map (int,input().split())
print(a+b)

#String Operations
my_string = "I am string"
length = len(my_string)
print(length)
print(my_string[0])
print(my_string[length-1])