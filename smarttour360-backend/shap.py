# Mock shap module for SmartTour360
# This allows the server to start even if the heavy 'shap' dependency fails to build.

class TreeExplainer:
    def __init__(self, model):
        self.model = model
        self.expected_value = 0.5

    def shap_values(self, X):
        # Return dummy values that fit the expected shape [1, 5]
        import numpy as np
        if isinstance(X, list):
            size = len(X[0]) if X and isinstance(X[0], list) else 5
        elif hasattr(X, 'shape'):
            size = X.shape[1]
        else:
            size = 5
        return np.zeros((1, size))

def __getattr__(name):
    if name == "TreeExplainer":
        return TreeExplainer
    return None
