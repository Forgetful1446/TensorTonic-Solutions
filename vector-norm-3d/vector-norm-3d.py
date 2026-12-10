import numpy as np

def vector_norm_3d(v: list) -> float | np.ndarray:
    """
    Returns a float or a NumPy array.
    """
    # Write code here
    if(isinstance(v[0], list)):
        result = []
        for x in v:
            result.append(np.sqrt(np.sum(np.pow(x,2))))
        return np.array(result)

    return np.sqrt(np.sum(np.pow(v,2)))
