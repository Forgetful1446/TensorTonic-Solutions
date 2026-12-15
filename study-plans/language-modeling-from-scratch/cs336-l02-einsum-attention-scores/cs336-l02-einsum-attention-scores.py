def attention_scores(q, k, num_heads):
    B, Sq, D = q.shape
    Sk = k.shape[1]
    dh = D // num_heads
    Q = q.reshape(B, Sq, num_heads, dh)
    K = k.reshape(B, Sk, num_heads, dh)
    return torch.einsum("bihr,bjhr->bhij", Q, K) / math.sqrt(dh)