import numpy as np

def entropy_node(y: list[int]) -> float:
    """
    Returns the Shannon entropy as a Python float.
    """
    # Write code here
    if len(y)==0:
        return 0.0
    y = np.array(y)
    val, count = np.unique(y, return_counts=True)
    probs = count/len(y)
    return -np.sum(np.dot(probs, np.log2(probs)))