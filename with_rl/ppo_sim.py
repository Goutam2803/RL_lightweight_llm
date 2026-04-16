def select_best(responses, advantages):
    # simulate PPO clipping
    clipped = [max(min(a, 2), -2) for a in advantages]

    best_idx = clipped.index(max(clipped))
    return responses[best_idx]