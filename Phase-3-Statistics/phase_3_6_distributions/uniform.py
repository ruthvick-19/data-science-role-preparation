class Uniform:
    def __init__(self,a,b):
        self.a = a
        self.b = b
        self.p = 1/b-a
        self.E = (a+b)/2
        self.var = (b-a)**2 / 12

    def __repr__(self):
        return f"Expected: {self.E} | Variance: {self.var}"

    def P(self,lower,upper):
        return (min(upper,self.b) - max(lower,self.a) ) / (self.b - self.a)

P = Uniform(10,30)
print(P)
print(P.P(15,25))
    