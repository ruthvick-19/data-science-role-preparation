def dictionaries_test():
    employee = {
        "name": "Kita",
        "age": 25
    }
    print(employee.get("salary"))
    employee = {
        "name": "Kita",
        "age": 25,
        "salary": 13000
    }
    del employee["age"]

    print(employee.keys())
    print(employee.values())
    print(employee.items())

    model_features = {"age", "salary", "experience"}
    available_features = {"age", "salary", "department", "city"}

    print(model_features | available_features)
    print(model_features & available_features)
    print(model_features - available_features)

def sets_test():
    numbers={20,20,30,30,10,10}
    print(numbers)
    features_a = {"age", "salary", "experience"}
    features_b = {"salary", "department", "experience"}

    print(features_a & features_b)

    departments = ["HR", "IT", "HR", "Finance", "IT", "IT"]
    unique_departments = set(departments)
    print(unique_departments)

dictionaries_test()
# sets_test()