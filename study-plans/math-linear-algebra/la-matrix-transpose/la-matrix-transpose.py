import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transpose as a float64 array.
    """
    A = np.array(A)
    nrows, ncols = A.shape
    A_T = np.zeros((ncols, nrows))
    for i in range(nrows):
        for j in range(ncols):
            A_T[j,i] = A[i,j]
    return A_T