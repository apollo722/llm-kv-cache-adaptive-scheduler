import numpy as np
import pandas as pd

def generate(n=200):
    np.random.seed(42)
    return pd.DataFrame({
        "req_len": np.random.randint(200, 8000, n),
        "arrival_rate": np.random.rand(n),
        "priority": np.random.rand(n)
    })
