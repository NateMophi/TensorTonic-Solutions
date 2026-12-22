import numpy as np

def matrix_vector_multiply(A: list, x: list) -> np.ndarray:
    """
    Returns the matrix-vector product as a float64 array.
    """
    A, x = np.array(A, dtype=float), np.array(x, dtype=float)
    return A@x