import numpy as np

def gauss_elimination_method(matrix):
    i = len(matrix)
    for j in range(i):
        for k in range(i-1-j):
            k+=j
            matrix[k+1] = matrix[k+1] - (matrix[j] * (matrix[k+1][j]/matrix[j][j]))
    det = 1
    for j in range(i):
        det *= matrix[j][j]
    return det


