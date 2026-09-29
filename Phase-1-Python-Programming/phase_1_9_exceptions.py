import traceback
try:
    a = int(input("Enter Number:\n"))
except ValueError as e:
    traceback.print_exc()
else:
    print(f"Entered value is {a}")
finally:
    print("Ending program")
try:
    try:
        c = 1/0
    except ZeroDivisionError:
        print("no no")
        raise ValueError
    except ValueError:
        print("hehehe")
    finally:
        print("End")
except Exception:
    print("not")


class NetworkTimeoutError(Exception):
    def __init__(self, message,status_code,retry_allowed=True):
        super().__init__(message)
        self.status_code = status_code
        self.retry_allowed = retry_allowed
try:
    raise NetworkTimeoutError("Connection failed", status_code=504)
except NetworkTimeoutError as e:
    print(f"Error occurred: {e}")
    print(f"Status Code: {e.status_code}")
    print(f"Should retry? {e.retry_allowed}")

value = input("Enter age: ")
try: 
    age = int(value)
except ValueError:
    print("Invalid age")
else:
    print(f"Valid age {age}")

salary = input("Enter salary: ")

try:
    salary = float(salary)

    if salary < 0:
        raise ValueError("Salary cannot be negative")

except ValueError as error:
    print(f"Invalid salary: {error}")

else:
    print(f"Valid salary: {salary}")

try:
    t1 = 1/0
except ZeroDivisionError:
    print("ohohoh")
print(t1)