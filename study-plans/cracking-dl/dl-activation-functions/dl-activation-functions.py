import numpy as np
import math

def activation_functions(x: float, activation: str) -> list:
    """
    Returns the activation value and analytical derivative.
    """
    if activation=="relu":
        return [max(0, x), 1 if x>0 else 0]
    if activation=="sigmoid":
        return [1/(1+np.exp(-x)), 1/(1+np.exp(-x))*(1 - 1/(1+np.exp(-x)))]
    if activation=="swish":
        return [x*1/(1+np.exp(-x)), 1/(1+np.exp(-x)) + (x*1/(1+np.exp(-x)))*(1 - 1/(1+np.exp(-x)))]
    if activation == "tanh":
        return [np.tanh(x), 1-np.tanh(x)**2]        
    
    if activation=="gelu":
        return [(x/2)*(1 + np.tanh(math.sqrt(2/math.pi)*(x+0.044715*x**3))), 0.5*(1 + np.tanh(math.sqrt(2/math.pi)*(x+0.044715*x**3))) + 0.5*x*(1 - np.tanh(math.sqrt(2/math.pi)*(x+0.044715*x**3))**2) * math.sqrt(2 / math.pi)* (1 + 3 * 0.044715 * x**2)]

    
    if activation=="leaky_relu":
        return [max(0.01*x, x), 1 if x>0 else 0.01]