import numpy as np
import matplotlib.pyplot as plt

def test1():
    x = np.linspace(-5,5,25)
    y = x**2
    plt.plot(x,y)
    plt.xlabel("x")
    plt.ylabel("f(x)")
    plt.title("f(x) = x2")
    plt.show()

test1()