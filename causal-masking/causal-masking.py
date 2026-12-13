import numpy as np

def apply_causal_mask(scores: list, mask_value: float = -1e9) -> np.ndarray:
    """
    Returns a causally masked NumPy array matching the shape of scores.
    """
    # Write code here
    scores = np.array(scores, dtype=float)

    size = scores.shape[-1]
    mask = np.triu(np.ones((size, size), dtype=bool), k=1)

    scores[..., mask] = mask_value

    return scores