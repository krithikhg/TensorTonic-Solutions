import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    # Write code here
    if (np.linalg.norm(a) < 1e-9 or np.linalg.norm(b) < 1e-9) :
        return 0.0
    return np.dot(a,b) / (np.linalg.norm(a) * np.linalg.norm(b))