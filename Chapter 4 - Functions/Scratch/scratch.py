try:
    test =  "seven" + 7
except ZeroDivisionError:
    print("Divide by zero boo boo")
except Exception as e: #catches all errors
    print(str(e))

eggs = "eggs"
def a():
    b()
    return None

def b():
    global eggs
    print(eggs) # eggs is local to a() so is not available for b()
    return None #functions implicitly return a None value of type NoneType
a()