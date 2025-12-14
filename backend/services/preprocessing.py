# backend/services/preprocessing.py
import numpy as np
import pandas as pd

def build_feature_vector(input_dict, feature_cols, fill_value=0.0):
    """
    input_dict: dict-like with feature name -> value
    feature_cols: list of expected features (order matters)
    returns: numpy array shape (1, n_features) with float values
    """
    x = []
    for c in feature_cols:
        v = input_dict.get(c, None)
        if v is None:
            x.append(float(fill_value))
        else:
            try:
                x.append(float(v))
            except Exception:
                # fallback: attempt to coerce via pandas
                x.append(float(pd.to_numeric(v, errors="coerce") if v is not None else fill_value))
    return np.array(x).reshape(1, -1)
