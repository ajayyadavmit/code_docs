def outer_function(x):  # Outer function
    def inner_function(y):  # Inner function (closure)
        return x + y  # Remembers 'x' from outer scope
    return inner_function  # Returns the closure

# Usage
add_5 = outer_function(5)  # 'add_5' remembers x=5
print(add_5(3))  # 8 (5 + 3)
print(add_5(10)) # 15 (5 + 10)

add_10 = outer_function(10)  # Different closure
print(add_10(3))  # 13




# Decorator IS a closure!
def my_decorator(func):  # Outer function takes a function
    def wrapper(*args, **kwargs):  # Inner function (closure)
        print("Before function call")
        result = func(*args, **kwargs)  # Remembers 'func' from outer scope
        print("After function call")
        return result
    return wrapper  # Returns the closure

# Usage as decorator
@my_decorator
def say_hello(name):
    print(f"Hello {name}!")

say_hello("Ram")
# Output:
# Before function call
# Hello Ram!
# After function call