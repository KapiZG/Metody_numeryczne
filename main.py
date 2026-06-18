import numpy as np
import Miejsca_zerowe
import Wyznaczniki_macierzy
import Interpolacja
import Fitowanie
import Calka_numeryczna


print("---Miejsca zerowe---")
def func(x): return 2*x**3 + 10
def diff_func(x): return 6*x**2

print("-Newton-")
x = Miejsca_zerowe.newton_method(func, diff_func, 10)
print(x, func(x))
print("-Bisection-")

x = Miejsca_zerowe.bisection_method(func, -10, 10)
print(x, func(x))

print("---Eliminacja gausa---")
matrix = np.random.randint(10, size=(10,10))

matrix2 =np.zeros((2,2), dtype=int)
matrix2[0][0] = 2
matrix2[0][1] = 3
matrix2[1][0] = 4
matrix2[1][1] = 10

print("-Przyklad 1-")
print(Wyznaczniki_macierzy.gauss_elimination_method(matrix))

print("-Przyklad 2-")
print(Wyznaczniki_macierzy.gauss_elimination_method(matrix2))

print("---Interpolacja---")
x_points = [1, 3, 6]
y_points = [1, 8, 14]

print("-Lagrange-")
print(Interpolacja.lagrange_interpolation(2.5, x_points, y_points))

print("-Newton-")
print(Interpolacja.newton_interpolation(2.5, x_points, y_points))

print("---Fitowanie---")
x = [3, 6, 9, 14]
y = [2, 14, 16, 28]
print(Fitowanie.least_squares_line(x, y))

print("---Calka numeryczna---")
def func(x): return 2*x**3 + 10
print(Calka_numeryczna.monte_carlo_integral(func, 1, 3))