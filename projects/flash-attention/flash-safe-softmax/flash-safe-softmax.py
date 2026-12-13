import math
import torch


def safe_softmax(scores: torch.Tensor) -> torch.Tensor:
    """
    Returns the softmax of each row of scores without overflowing.
    """
    m = torch.max(scores, dim=-1, keepdim=True).values
    exp = torch.exp(scores - m)
    result = exp / torch.sum(exp, dim=-1,  keepdim=True)
    return torch.nan_to_num_(result, nan=0.0).to(torch.float64)
