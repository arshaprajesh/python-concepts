


#*numbers collects all arguments into a tuple:

def my_function(*numbers):
    if len(numbers) == 0:
        return None
    max_num = numbers[0]
    for num in numbers:
        if num > max_num:
            max_num = num
    return max_num

#The **kwargs is used to pass a variable number of keyword arguments. (arguments passed with key=value pairs).

def display_info(**details):

    for key, value in details.items():
       print(f"{key}: {value}")