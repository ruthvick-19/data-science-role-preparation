# nested functions:
def hello(x):
    def world(y):
        return x+y
    return world

a = hello(7)
b = a(8)
print(b)

def train(a,b):
    print(a+b)

train(1,b=2)

x = 20
def test1():
    x=5
    print(x)
test1()
print(x)

def calc(*numbers):
    print(type(numbers))

calc(10,20,30)

def show_details(**details):
    print(details)
    print(type(details))

show_details(
    name="Kita",
    age=25,
    department="Data Science"
)

"""Write a function called calculate_mean that:

accepts a list of numbers
returns their mean
does not print the result"""
def calculate_mean(numbers):
    if len(numbers)>0:
        return sum(numbers)/len(numbers)
    else:
        return 0
list_num=[]
print(calculate_mean(list_num))

calculate_square = lambda x: x ** 2
print(calculate_square(5) )
