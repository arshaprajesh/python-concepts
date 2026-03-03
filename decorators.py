
#The way to modify or extend the behavior of functions or methods, without changing their actual code.
#reusable
def logging(func):
    def wrapper(*args):
        print("start logging..")
        result = func(*args)
        print("ending log..")
        return result
    return wrapper





