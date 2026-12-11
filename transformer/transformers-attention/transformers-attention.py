import torch
import math

def scaled_dot_product_attention(Q: torch.Tensor, K: torch.Tensor, V: torch.Tensor) -> torch.Tensor:
    """
    Returns the scaled dot-product attention output.
    """
    S = Q @ K.transpose(-2,-1)
    S_scaled = S / math.sqrt(K.size(-1))
    W = torch.softmax(S_scaled,  dim=-1)
    return W @ V
