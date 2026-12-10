import numpy as np

def angle_between_3d(v: list, w: list) -> float:
    """
    Returns the angle as a float.
    """
    # Write code here
    v2 = np.linalg.norm(v)
    w2 = np.linalg.norm(w)

    return np.arccos(np.dot(v,w) / (v2 * w2))