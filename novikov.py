#this is for test
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def divide(a, b):
    if b == 0:
        return "division by zero"
    return a / b

def sort_list(lst):
    return sorted(lst)

print(add(5, 3))
print(subtract(10, 4))
print(divide(10, 2))
print(sort_list([5, 2, 9, 1]))
