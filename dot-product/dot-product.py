import numpy as np

def dot_product(x: list, y: list) -> float:
    """
    Returns the dot product as a float.
    """
    # Write code here
    xnp = np.array(x)
    ynp = np.array(y)
    result = np.dot(xnp,ynp)
    return result 
    pass