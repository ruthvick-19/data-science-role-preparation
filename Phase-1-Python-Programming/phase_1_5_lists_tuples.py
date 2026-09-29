def test_lists():
    data = ["age", "salary", "experience", "department", "city"]

    print(data[0])
    print(data[-1])
    print(data[1:4])

    data = ["age", "salary", "experience"]

    data.append("department")
    data[1] = "income"
    data.remove("age")

    print(data)

    numbers = [10, 20, 30]

    numbers.append(40)
    # [10, 20, 30, 40]

    numbers.insert(1, 15)
    # [10, 15, 20, 30, 40]

    numbers.pop()
    # removes the last element → 40
    # [10, 15, 20, 30]

def test():
    a = ["age", "salary"]
    b = a

    b.append("experience")

    print(a)
    print(b)

test()

ages = [25, 30, 28, 35]
ages.append(40)
for i in range(len(ages)):
    if ages[i]==30:
        ages[i]=31

ages.remove(60)
print(ages)

"""
You need to:

Add a new age 40
Change 30 to 31
Remove 28
"""