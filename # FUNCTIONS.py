# FUNCTIONS
#SYNTAX:
def function name():
#code block
print("hello,world!")
#Example
def greet()
print("welcome to python functions!")
greet()

# Passing parameters and arguments
Example:
def greet _user (name):
print ("hello,name")
greet_user("hero")
greet_user("akhila")
#output:hello,akhila
#Function argument types
#a positional arguments
Example:
def add(a,b)
print("sum is:",a+b)
#Key word argument
Example:
def introduce (name,age)
print (f"my name is{name}and iam{age}years old.")
introduce(age=29,name="hero")
#b default arguments 
Example:
def greet(name="guest")
print("hello,name")
greet()
#  output: hello guest
greet("akhila")
#output :hello,akhila
Scoop of variables
# Global variable x=100
def func():
#local variable 
y=50
print("inside function,x=") #access global
print("inside function,y=",y) #access func()