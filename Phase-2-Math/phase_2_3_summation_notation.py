def sum_squared(values):
    total = 0
    for x in values:
        total += x**2
    return total

values = [2,3,4]
print(sum_squared(values))