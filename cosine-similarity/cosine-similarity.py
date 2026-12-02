import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    # Write code here
    xnp = np.array(a)
    ynp = np.array(b)
    xnorm = np.linalg.norm(xnp)
    ynorm = np.linalg.norm(ynp)
    if(xnorm == 0 or ynorm == 0):
        return 0
    cos = np.dot(xnp,ynp)/(xnorm*ynorm)
    return cos
    pass