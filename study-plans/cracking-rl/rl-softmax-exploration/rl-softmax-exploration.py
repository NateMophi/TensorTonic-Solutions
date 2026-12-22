import math

def softmax_action_probs(Q_values: list, tau: float) -> list:
    """
    Returns the action-probability list. Rounding to four decimals is optional.
    """

    W = [math.exp((val - max(Q_values))/tau) for val in Q_values]
    return [val/sum(W) for val in W]