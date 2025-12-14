# backend/services/interest_weighting.py
from backend.model.interest_mapping import interest_to_career
import numpy as np

def build_interest_vector(interests, career_classes):
    """
    interests: list of strings (user input)
    career_classes: list of career names (same order as model classes)
    returns: numpy array shape (n_classes,) with values 0..1
    """
    career_idx = {c: i for i, c in enumerate(career_classes)}
    vec = np.zeros(len(career_classes), dtype=float)

    if not interests:
        return vec

    for raw in interests:
        if not raw:
            continue
        key = raw.strip().lower()
        matched = None

        # 1) exact key
        if key in interest_to_career:
            matched = interest_to_career[key]
        else:
            # 2) substring / token match
            for k in interest_to_career:
                if k in key or key in k:
                    matched = interest_to_career[k]
                    break
        if matched is None:
            # try splitting tokens
            tokens = key.split()
            for t in tokens:
                if t in interest_to_career:
                    matched = interest_to_career[t]
                    break
        if matched is None:
            # unknown interest -> skip
            continue

        # add weights
        for career_name, w in matched.items():
            if career_name in career_idx:
                vec[career_idx[career_name]] += float(w)

    # normalize to 0..1 (by max)
    if vec.max() > 0:
        vec = vec / vec.max()
    return vec

