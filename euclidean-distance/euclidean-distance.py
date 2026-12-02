import numpy as np
import math
def euclidean_distance(x: list, y: list) -> float:
    """
    Returns the Euclidean distance as a Python float.
    """
    # Write code here
    result = 0
    n = len(x)
    for i in range(0,n):
        result += (x[i]-y[i])*(x[i]-y[i])
    result = math.sqrt(result)
    return result 
    pass