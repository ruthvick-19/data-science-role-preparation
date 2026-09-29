# 1.1 - Syntax
- Nothing to add

# 1.2 Data Types:
- Nothing to add

# 1.3 - Operators:
## Membership Operators:
This answers if the value is present in a collection or not
Uses: in, not in
Example:
names = ["Amit","Priya","Rahul"]
print("Priya" in names) -> True
print("Kiran" in names) -> False
print("Kiran" not in names) -> True

Also works with strings:
name = "Kita"
print("K" in name) -> True
print("z" in name) -> False
print("ita" in name) -> True

## Identity Operators:
This answers if these 2 variables are referring to the exact same object
Uses: is, is not
This is not the same as '=='
'==' asks if the objects have same values
'is' asks if the 2 variables are pointing to same object
Example:
a = [1,2,3]
b = [1,2,3]
print(a==b) -> True
print(a is b) -> False
### Special Case: None
instead of "a == None", python convention is "a is None"

# 1.4 Conditional Statements
- Nothing to add

# 1.5 Lists and Tuples
## Lists:
- Lists can be modified(mutable). 
- They are declared inside '[]'.

## Tuples:
- Tuples cant be modified(immutable). 
- The are declared inside '()'.

# 1.6 Dictionaries and Sets
## Dictionaries:
- Dictionaries can have None as key as well as value, but can only have one key as None
## Sets:
- Sets dont have duplicates
- Sets can have None, when there are multiple None in an List and that List is changed to a set, it will have only one None.

# 1.7 Functions
- declared using the key def
- function names can start with alphabets, underscore. Other characters are not allowed on the beginning
- a variable declared outside of any function will have global scope status. the ones declared inside function will have local scope. a global scope variable can be modified inside a function using "global" tag. 
Eg:
x = 10
def test():
    global x
    x = 20
test()
print(x) -> This will be 20
- Also you can declare global variables inside a function. Once the function is run, that variable will be available in global scope.
Eg:
def test():
    global x
    x = 20
test()
print(x) -> Even though x is not defined outside the function, global declaration inside test() makes x at global scope
- A lambda is essentially a small anonymous function. These are restricted to a single expression
Eg:
calculate_square = lambda x: x ** 2
calculate_square(5) -> 25

# 1.8 Strings
- str.replace() replaces all occurances
- str.find(search_value) finds the first instance at which search value is, if there isnt any, returns -1
- .find() works only on String object and returns -1 if it is not able to find the value, .index() works on strings, sets, tuples and returns ValueError if substring doesnt exist

# 1.9 Exception Handling
- Common Exceptions:
| Exception                             | Typical situation                                  |
| ------------------------------------- | -------------------------------------------------- |
| `ValueError`                          | Value has an inappropriate format                  |
| `TypeError`                           | Operation involves an inappropriate type           |
| `IndexError`                          | List/sequence index doesn't exist                  |
| `KeyError`                            | Dictionary key doesn't exist                       |
| `FileNotFoundError`                   | File doesn't exist                                 |
| `ZeroDivisionError`                   | Division by zero                                   |
| `NameError`                           | Variable/name doesn't exist                        |
| `AttributeError`                      | Object doesn't have the requested attribute/method |
| `ImportError` / `ModuleNotFoundError` | Import cannot be performed                         |


# 1.10 File Handling
## Open a file:
- file = open("filename.txt", "r")
        open()
        │
        ├── "filename.txt" → which file?
        │
        └── "r"           → what do we want to do with it?
    r -> read
    w -> write/replace
    a -> append
    x -> create a new file

    file = open("employees.txt", "r")
    data = file.read()
    print(data)
    file.close()

## Close a file: Why do we close it?
- When python opens a file, it uses a system resource. We should release that resource when we are finished.

## Safer way to close the file:
- Using with the file closes automatically once the required code is executed, even if something goes wrong inside the block.
Eg:
with open("employees.txt", "r") as file:
    data = file.read()
    print(data)

- The open function gives us a file object. So we give that object the name "file" or anything that is proper and then use 
--- file.read()
or
--- file.readline()
or
--- file.readlines()
to read the contents of the file

## Reading line by line:
with open("employees.txt", "r") as file:
    for line in file:
        print(line)
- This helps us not read a large file directly into the memory, it reads line by line, so memory consumption is less.
- But running directly this will give an extra line as each line contains a "\n" at the end.
with open("employees.txt","r") as file:
    for line in file:
        line = line.strip()
        print(line)

## read()
- Reads the whole file
with open("employees.txt","r") as file:
    data = file.read()
- data becomes one large string

## readline()
- Reads one line
with open("employees.txt","r") as file:
    first_line = file.readline()
    print(first_line)
- prints the first line in the file

## readlines()
- Reads all lines and gives you a list
with open("employees.txt","r") as file:
    lines = file.readlines()
- This would give us something like:
    [
        "Rahul,28,70000\n",
        "Priya,31,65000\n",
        "Amit,25,55000\n"
    ]

- Refer file phase_1_10_file_handling.py for exmaple uses for handling json and csv files

# 1.11 Modules & Packages
## Module
- A module is simply a Python file (.py) containing Python code that can be reused from another Python file.
- Different methods to import a module:
    import a
    from a import b
    from a import b,c
    import a as b

## Packages
- A package is a way to organize multiple related modules into a directory.
- Historically __init__.py was important for python to recognize a directory as package. It can be kept empty or it can be used to run basic functions to be run whenever this package is imported.
    __init__.py
        │
        ├── can contain package initialization code
        │
        └── can expose selected functionality
            from modules inside the package

# 1.12 OOP
## Class:
- A class is a blueprint/template for creating objects
- Object is an actual instance of a class
- Attribute is simply data associated with an object
- Method is a function associated with an object/class

## Encapsulation:
- Keeping an object's data and the logic that controls that logic together.
Eg: Adding a check for salary validation to stop object creation if salary is negative
- variables like salary can be later modified in code by directly accessing them. The "_" in front of a variable conventionally means that the attribute is for internal purpose only, but it is not strict access restriction. It can be modified and used.
- Using "__" protects to some extent making the variable private but that too can be accesses by using the _className__attribute. So that too is not fully protected.
- One useful way to control access is to use @property. Refer phase1_12_oop_practice for more info and example.

## Inheritance:
- Inheritance follows a "is-a" relationship
- Suppose we have a Employee class. When creating a manager class, we can inhert the Employee class to manager class as Manager "is-a" Employee as well.
- The super() is used to invoke the functions in the parent class which is inherted.
- A child class can also provide its own version of a method - This is called method overriding.
- Python does support multiple inhertance as well and if there is any method conflict(same method in many parent classes), then the method from the most left sided parent will be executed.

## Composition:
- Composition follow a "has-a" relationship
-  Suppose we have a Employee class. Lets say the employee has an address with different fields. So the address can be created into a single class and that instance can be passed to the Employee class. So the Employee "has-a" Address class.

# 1.13 Debugging
- Debugging is a process of finding and fixing problems in a program. It isnt just about fixing error messages, its also about finding incorrect behavior.
- 3 categories of problems: Syntax errors, Runtime Errors, Logical Errors
- Use this process to identify a error:
        1. Read the error
            ↓
        2. Identify the exception type
            ↓
        3. Find the relevant line
            ↓
        4. Inspect the values involved
            ↓
        5. Determine why the value/state is wrong
            ↓
        6. Make the smallest sensible fix
            ↓
        7. Run the program again
            ↓
        8. Verify the result
