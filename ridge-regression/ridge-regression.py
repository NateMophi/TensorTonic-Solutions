import numpy as np

def ridge_regression(X: list, y: list, lam: float) -> list:
    """
    Returns the ridge-regression weight vector.
    """
    # Write code here
    X = np.array(X)
    y = np.array(y)
    n_samples, n_features = X.shape
    return np.linalg.inv(X.T@X + lam*np.eye(n_features)) @ X.T@y