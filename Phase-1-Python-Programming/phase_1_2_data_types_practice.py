# Basic data types
age = 25
height = 5.8
name = "Kita"
is_student = False
salary = 13000.0
unknown_value = None
print(age,type(age))
print(height,type(height))
print(name,type(name))
print(is_student,type(is_student))
print(salary,type(salary))
print(unknown_value,type(unknown_value))

print("is name string?", type(name)==str)

# Type conversion - boolean
print(bool(""))
print(bool("Hello"))
print(bool(-1))
print(bool("0"))
print(bool(None))

print(round(3.5))