def cube(number):
    return number**3

def by_3(number):
    if number % 3 == 0:
        return cube(number)
    else:
        return False
    
a = int(input("Enter a number: "))
print(by_3(a))
