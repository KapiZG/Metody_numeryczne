def least_squares_line(x, y) :
    n = len(x)

    sx = sum(x)
    sy = sum(y)
    sxx = sum(xi ** 2 for xi in x)
    sxy = sum(xi * yi for xi, yi in zip(x, y))

    den = n * sxx - sx**2

    if den == 0 :
        raise ValueError("Couldnt create a line")

    a = (n * sxy - sx * sy) / (n * sxx - sx ** 2)
    b = (sy - a * sx) / n

    return a, b