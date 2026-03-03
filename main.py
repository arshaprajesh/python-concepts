from argsAndKwargs import my_function, display_info
from decorators import logging



#decorators
@logging
def add(num1, num2):
    print(num1 + num2)

@logging
def sub(num1, num2):
    print(num1 - num2)

add(10, 2)
sub(10, 2)

#args

result = my_function(3, 7, 2, 9, 1)
print(result)

#Kwargs
result = display_info(name="Alice", age=30, city="New York")
