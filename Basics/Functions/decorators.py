def my_decorator(func):
    def wrapper():
        print("something is happening before func calling")
        func()
        print("something is happening after func calling")
    return wrapper
        

@my_decorator
def say_hello():
    print("Says Hi")
    
say_hello()