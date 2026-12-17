from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    # Write code here
    x = sorted(x)
    freq = Counter(x)
    min_key = []
    for key, val in freq.items():
        if val==max(freq.values()):
            min_key.append(key)
    return {"mean":np.mean(x), "median":np.median(x), "mode":min(min_key)}
    