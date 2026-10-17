import numpy as np

def basic():
    scores = np.array([75, 80, 65, 90, 85])

    updated_scores = scores + 5
    print(updated_scores)

    a = [1,2,3]
    print(a*2)

    b = np.array(a)
    print(b*2)

def ex1():
    a = np.array([10,20,30,40,50])
    print(a)

def ex2():
    a = np.array([10,20,30,40,50])
    print(a)
    b = a + 10
    print(b)

def ex3():
    prices = np.array([100,200,300])
    discounted_prices = prices * 0.9
    print(discounted_prices)

def dim_arrays():
    a = np.array([10,20,30,40,50])
    b = np.array([
        [1,2,3],
        [4,5,6],
        [7,8,9]
    ])
    c = np.array([
        [1],
        [2],
        [3]
    ])
    for name, arr in [("a",a),("b",b),("c",c)]:
        print(f"Array {name}:")
        print("Dimension:", arr.ndim)
        print("Shape:", arr.shape)
        print("Size:", arr.size)
        print()

def zeros():
    z = np.zeros((2,3),dtype=int)
    print(z)

def use_arange():
    a = np.arange(2,21,2)
    print(a)

def use_linspace():
    a = np.linspace(0,30,6)
    print(a)

def reshaping():
    a = np.arange(1,13)
    b = a.reshape((3,4))
    print(a)
    print(a.shape)
    print(b)
    print(b.shape)

    a = np.array([5,10,15,20])
    b = a.reshape((4,1))
    print(b)
    print(b.shape)

def indexing():
    a = np.array([12, 24, 36, 48, 60, 72])
    print(a[2])
    print(a[-1])
    print(a[1:4])
    b = np.array([
        [10, 20, 30],
        [40, 50, 60],
        [70, 80, 90]
    ])
    print(b[1,1])
    print(b[2])
    print(b[:,1])

    scores = np.array([45, 78, 92, 56, 88, 34])
    print(scores[(scores >= 70) & (scores<90)])

    a = np.array([5, 12, 18, 25, 30, 42])
    b = a[a>=20]
    print(b)
    b = a[(a>10) & (a<30)]
    print(b)
    b = a[(a<10) | (a>30)]
    print(b)

def vectorization():
    sales = np.array([120, 150, 90, 200, 170])
    new_sales = sales * 1.1
    print(new_sales)
    print(np.sum(sales))
    print(np.mean(sales))
    print(np.sum(sales[sales > 150]))

def broadcasting():
    sales = np.array([
        [100, 200, 300],
        [150, 250, 350]
    ])
    adjustments = np.array([10, 20, 30])
    result = sales + adjustments
    print(result)

    a = np.array([10, 20, 30])
    print(a+5)
    a = np.array([
        [1, 2, 3],
        [4, 5, 6]
    ])
    b = np.array([10, 20, 30])
    c=a+b
    print(c)
    print(c.shape)

    a = np.array([10, 20, 30, 40, 50, 60])
    print(a[1:4])
    print(a[-2:])
    a = np.array([
        [1, 2, 3],
        [4, 5, 6]
    ])
    

broadcasting()
