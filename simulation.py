
import numpy as np

def monte_carlo():
    results = []
    for _ in range(500):
        value = 10000
        for _ in range(30):
            value *= (1 + np.random.normal(0.07, 0.15))
        results.append(value)

    return {
        "median": float(np.median(results)),
        "best": float(np.max(results)),
        "worst": float(np.min(results))
    }
