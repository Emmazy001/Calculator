def add(a,b):
    return a+b
def subtract(a,b):
    return a-b
def multiply(a,b):
    return a*b
def divide(a,b):
    try:
        print(a/b)
    except ZeroDivisionError:
        print('division by zero not possible')
