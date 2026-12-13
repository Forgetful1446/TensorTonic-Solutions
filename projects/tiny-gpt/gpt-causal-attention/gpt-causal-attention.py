import math
import torch


def causal_attention(q: torch.Tensor, k: torch.Tensor, v: torch.Tensor) -> tuple:
    """
    Returns (output, weights) where each position attends only to itself and earlier positions.
    """
    s = (q @ k.transpose( -2, -1)) / math.sqrt(k.size(-1))
    T = s.size(-1)
    mask = torch.triu(torch.ones(T, T, dtype=torch.bool),diagonal=1)
    S = s.masked_fill(mask, float('-inf'))
    A = torch.softmax(S, dim=-1).nan_to_num_(nan=0)
    O = A @ v

    return O, A