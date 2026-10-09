import math
import random
def prob_func(lamda):
    def prob(k):
        p = math.exp(-lamda) * (lamda**k) / math.factorial(k)
        return p
    return prob

P = prob_func(lamda=6)
print(f"{P(k=3):.4f}")
    