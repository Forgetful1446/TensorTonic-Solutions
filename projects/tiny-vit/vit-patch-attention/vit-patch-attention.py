import torch
import math


def attention(q: torch.Tensor, k: torch.Tensor, v: torch.Tensor) -> tuple:
    """
    Returns (output, weights): output (B, H, N, d) and attention weights (B, H, N, N).
    """
    S = q @ k.transpose(-2,-1)
    S_scaled = S / math.sqrt(k.size(-1))
    W = torch.softmax(S_scaled,  dim=-1)
    return W @ v, W
