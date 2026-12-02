import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    # Write code here
    rows = len(A)
    cols = len(A[0])
    mat = np.zeros((cols,rows))
    for i in range(0,rows):
        for j in range(0,cols):
            mat[j][i] = A[i][j]
    return mat
    pass
