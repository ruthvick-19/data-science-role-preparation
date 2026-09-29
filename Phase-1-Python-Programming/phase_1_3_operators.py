def Membership():
    # Membership Operator
    ## In List
    names = ["Amit","Priya","Rahul"]
    print("Priya" in names)
    print("Kiran" in names) 
    print("Kiran" not in names) 
    ## In String
    name = "Kita"
    print("K" in name)
    print("z" in name)
    print("ita" in name)
    column = "salary"

    print("sal" in column)
    print("Salary" in column)
    print("ary" not in column)
    print("x" in column)
    print("="*90)

def identity():
    # Identity operators
    a = [1,2,3]
    b = [1,2,3]
    print(a==b)
    print(a is b)

    c = None
    print(c==None)
    print(c is None)

def test():
    result = None
    value = 0

    print(result is None)
    print(result is not None)
    print(value is None)
    print(value == None)

if __name__=="__main__":
    test()