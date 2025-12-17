def g(x):
    return (x + 2)**(1/3)  # пример преобразования x = g(x)

def fixed_point(x0, tol=1e-5, max_iter=100):
    x = x0
    for i in range(max_iter):
        x_new = g(x)
        if abs(x_new - x) < tol:
            return x_new
        x = x_new
    return x

root = fixed_point(1.5)
print("Root:", root)