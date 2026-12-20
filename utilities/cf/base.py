"""Base class for collaborative filtering recommenders."""

from abc import ABC, abstractmethod
import numpy as np
import pandas as pd

class BaseRecommender(ABC):
    """Shared contract for Baseline, UserKNN, ItemKNN, FunkSVD, and ALS."""
    def __init__(self):
        self.train_df_matrix: pd.DataFrame = None
        self.user_to_idx: dict[int, int] = {}
        self.idx_to_item: dict[int, int] = {}
        self.global_mean: float = 3.0

    def _index_matrix(self, train_matrix: pd.DataFrame) -> np.ndarray:
        """Cache ID lookups and return a float array where NaN marks unrated pairs"""
        self.train_df_matrix = train_matrix
        self.user_to_idx = {uid: i for i, uid in enumerate(train_matrix.index)}
        self.idx_to_item = {i: iid for i, iid in enumerate(train_matrix.columns)}
        arr = train_matrix.to_numpy(dtype=np.float32)
        self.gloabal_mean = float(np.nanmean(arr))
        return arr

    @abstractmethod
    def fit(self, train_matrix: pd.DataFrame):
        """Fit similarities or latent factors to the training user-item matrix."""
        pass

    @abstractmethod
    def predict_user_scores(self, user_idx: int)->np.ndarray:
        """Return 1D array of predicted ratings for all items for a given user"""
        pass

    def predict(self, user_id: int, item_id: int, clip: bool = True)-> float:
        if user_id not in self.user_to_idx or item_id not in self.train_df_matrix.columns:
            return self.global_mean
        u_idx = self.user_to_idx[user_id]
        i_idx = self.idx_to_item[item_id]
        score = float(self.predict_user_scores(u_idx)[i_idx])
        return float(np.clip(score, 1.0, 5.0)) if clip else score

    def recommend(self, user_id: int, movies_df: pd.DataFrame, n_recs: int = 5)-> pd.DataFrame:
        """Score every unrated movie at once and return top-N recommendations"""
        u_idx = self.user_to_idx[user_id]
        scores = self.predict_user_scores(u_idx)

        already_watched = ~np.isnan(self.train_df_matrix.iloc[u_idx].to_numpy())
        scores[already_watched] = -np.inf

        top_indices = np.argsort(scores)[::-1][:n_recs]
        top_ids = [self.idx_to_item[i] for i in top_indices]
        title_map = movies_df.set_index("item_id")["title"]

        return pd.DataFrame({
            "item_id": top_ids,
            "title": [title_map.get(iid, "Unknown") for iid in top_ids],
            "predicted_rating": np.round(scores[top_indices],2)
        })

    