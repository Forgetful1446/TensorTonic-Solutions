import numpy as np

def angle_between_3d(v: list, w: list) -> float:
    """
    Returns the angle as a float.
    """
    # Write code here
    v2 = np.linalg.norm(v)
    w2 = np.linalg.norm(w)

    if v2 == 0 or w2 == 0:
        return np.nan

    angle = np.dot(v,w) / (v2 * w2)
    angle = np.clip(angle, -1, 1)
    return float(np.arccos(angle))