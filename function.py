# ======= basic function =======
def greet():
    print("Hello, Python!")

greet()

# ======= multiple and no arguments =======
def say_hello():
    print("Hello, World!")

def display_info(name, age, country):
    print(f"Name: {name}, Age: {age}, Country: {country}")

say_hello()
display_info("Somsak", 25, "Thailand")

# ======= multiple and no output =======
def no_output_func():
    x = 10

def get_min_max(numbers):
    return min(numbers), max(numbers)

result_none = no_output_func()
print("No output result:", result_none)

minimum, maximum = get_min_max([10, 5, 20, 3, 15])
print(f"Min: {minimum}, Max: {maximum}")

# ======= nested functions =======
def outer_function(text):
    def inner_function():
        print(f"Inner function reads: {text}")

    inner_function()

outer_function("Data Science")

# ======= global and local variables =======
x = 10

def modify_variable():
    global x
    x = 20
    y = 5
    print("Inside function x:", x)

modify_variable()
print("Outside function x:", x)

# ======= default arguments =======
def power(base, exponent=2):
    return base ** exponent

print(power(4))
print(power(4, 3))

# ======= *args and **kwargs =======
def sum_all(*args):
    return sum(args)

def print_details(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

print("Sum:", sum_all(1, 2, 3, 4, 5))
print_details(course="Python", level="Advanced", duration="3 hours")

# ======= literal arguments =======
from typing import Literal

def set_mode(mode: Literal['read', 'write', 'append']):
    print(f"File mode set to: {mode}")

set_mode('read')

# ======= recursive functions =======
def fibonacci(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)

for i in range(10):
    print(f"F({i}) = {fibonacci(i)}")

# ======= lambda functions =======
add = lambda a, b: a + b
print("Result of lambda addition:", add(10, 20))

numbers = [1, 2, 3, 4, 5]
squared = list(map(lambda x: x**2, numbers))
print("Squared list:", squared)