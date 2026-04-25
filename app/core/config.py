"""Global configuration and state management."""

import pandas as pd
from typing import Optional


class DataStore:
    """Global data store for the application."""
    
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(DataStore, cls).__new__(cls)
            cls._instance.dataset = None
        return cls._instance
    
    def set_dataset(self, df: pd.DataFrame) -> None:
        """Set the dataset."""
        self.dataset = df
    
    def get_dataset(self) -> Optional[pd.DataFrame]:
        """Get the dataset."""
        return self.dataset
    
    def is_loaded(self) -> bool:
        """Check if dataset is loaded."""
        return self.dataset is not None
    
    def clear_dataset(self) -> None:
        """Clear the dataset."""
        self.dataset = None


# Global instance
data_store = DataStore()

