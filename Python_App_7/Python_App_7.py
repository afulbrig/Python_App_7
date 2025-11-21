# This Applications is for learning how to create and use functions

print("Welcome to Python Application 7.")
print()
print("This application will be used to demonstrate what we've learned about creating and using functions.")


# First we are going to define a function using def

def greet():
    print("Hello, user!")


print()
print()

# We are now going to call the function greet that we created above

greet()

print()
print()

# Let's now try adding in input parameters

print("We are nowing going to add parameters to our function.")
print("We are going to create a new function, and then provide two user names for the program to greet.")

def greeting(name):
    print(f"Hello, {name}!")

print()
print()

greeting("User")
greeting("Admin")


print()
print()

print("Let's try creating a function that returns a value.")
print("We are going to create the function add and provide it with two values, 5 and 3.")
print("Our new function should add these values together and print out the new value.")

print()
print()

# We create add using def and tell it we will be providing two different parameters
# Using return, we tell Python that when this function is called, add the two supplied parameters together

def add(x, y):
    return x + y

# We now create "result" which using our new function "add" and provides it two parameters

result = add(5, 3)

# We now output the result of providing the parameters to our function

print(result)

print()
print()

print("Now lets let the user provide the values to be added.")

print()

a = int(input("Please provide a numerical value for the first number: "))
b = int(input("Please provide a numerical value for the second number: "))

print()

# now lets create a function that will use those new values

def add_new(a, b):
    return a + b

result = add_new(a, b)

print(result)

print()

print("Let's now create function that will convert Celsius to Fahrenheit.")

temp = float(input("Please provide the temperature in Celsius: "))

def c_to_f(celsius):
    return(celsius * 9/5) + 32


print()

print(f"We now convert {temp} to Fahrenheit.")

print(c_to_f(temp))
