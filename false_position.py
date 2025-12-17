def f(x):
    return x**3 - x - 2

def false_position(a, b, tol=1e-5, max_iter=100):
    if f(a) * f(b) >= 0:
        print("False Position method fails.")
        return None
    for i in range(max_iter):
        c = b - f(b)*(b - a)/(f(b) - f(a))
        if abs(f(c)) < tol:
            return c
        if f(a) * f(c) < 0:
            b = c
        else:
            a = c
    return c

root = false_position(1, 2)
print("Root:", root)