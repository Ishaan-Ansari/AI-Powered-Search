from abc import ABC, abstractmethod
import numpy as np
import pandas as pd

class BaseRecommender(ABC):
    """Shared contract for Baseline, UserKNN, ItemKNN, FunkSVD, and ALS."""
    def __init__(self):
        self.train_df_matrix: pd.DataFrame = None
        self.user_to_idx: dict[int, int] = None
        self.idx_to_item: dict[int, int] = None
        self.global_mean: float = 3.0


    