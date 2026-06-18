import numpy as np

def l_k(x, x_points, k):
    i = len(x_points)
    product = 1
    for j in range(i):
        if j != k:
            product *= (x - x_points[j]) / (x_points[k] - x_points[j])
    return product

def lagrange_interpolation(x, x_points, y_points):
    i = len(x_points)
    su = 0
    for j in range(i):
        su += y_points[j] * l_k(x, x_points, j)
    return su

def newton_coefficient(x_points, y_points):
    i = len(x_points)
    table = np.zeros((i, i))
    for j in range(i):
        table[j][0] = y_points[j]
    
    for j in range(1, i):
        for k in range(i - j):
            table[k][j] = (table[k + 1][j - 1] - table[k][j - 1]) / (x_points[k + j] - x_points[k])
    return table[0]

def newton_interpolation(x, x_points, y_points):
    coeffs = newton_coefficient(x_points, y_points)
    i = len(coeffs)
    result = coeffs[0]
    product = 1
    for j in range(1, i):
        product *= (x - x_points[j - 1])
        result += coeffs[j] * product
    return result
