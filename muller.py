import cmath

def f(x):
    return x**3 - x - 2

def muller(x0, x1, x2, tol=1e-5, max_iter=100):
    for i in range(max_iter):
        h1 = x1 - x0
        h2 = x2 - x1
        b1 = (f(x1) - f(x0))/h1
        b2 = (f(x2) - f(x1))/h2
        d = (b2 - b1)/(h2 + h1)
        b = b2 + h2*d
        D = cmath.sqrt(b**2 - 4*f(x2)*d)
        if abs(b + D) > abs(b - D):
            E = b + D
        else:
            E = b - D
        if E == 0:
            return None
        h = -2*f(x2)/E
        x3 = x2 + h
        if abs(h) < tol:
            return x3
        x0, x1, x2 = x1, x2, x3
    return x3

root = muller(1, 1.5, 2)
print("Root:", root)