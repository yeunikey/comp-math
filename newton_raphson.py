def f(x):
    return x**3 - x - 2

def df(x):
    return 3*x**2 - 1  # производная

def newton_raphson(x0, tol=1e-5, max_iter=100):
    x = x0
    for i in range(max_iter):
        x_new = x - f(x)/df(x)
        if abs(x_new - x) < tol:
            return x_new
        x = x_new
    return x

root = newton_raphson(1.5)
print("Root:", root)