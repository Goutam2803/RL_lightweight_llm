import numpy as np

def compute_advantages(rewards):
    baseline = np.mean(rewards)
    return [r - baseline for r in rewards]