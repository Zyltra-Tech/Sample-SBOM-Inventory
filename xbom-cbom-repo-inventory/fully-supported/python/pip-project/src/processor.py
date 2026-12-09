"""
XBOM Sample — Data Processor Module.

Demonstrates usage of pandas, numpy, and python-dateutil (imported as dateutil).
The dateutil import is a key test case: the import name 'dateutil' maps to the
PyPI package 'python-dateutil'.
"""

from datetime import datetime
from typing import Optional

import numpy as np
import pandas as pd
from dateutil import parser as dateutil_parser
from dateutil.relativedelta import relativedelta


class DataProcessor:
    """Processes tabular data using pandas and numpy."""

    def __init__(self, config: dict) -> None:
        self.config = config
        self.date_format = config.get("date_format", "%Y-%m-%d")
        self.fill_strategy = config.get("fill_strategy", "mean")

    def transform(self, df: pd.DataFrame) -> pd.DataFrame:
        """Apply transformations to the input DataFrame."""
        df = self._normalize_dates(df)
        df = self._fill_missing(df)
        df = self._compute_statistics(df)
        return df

    def _normalize_dates(self, df: pd.DataFrame) -> pd.DataFrame:
        """Parse and normalize date columns using python-dateutil."""
        date_columns = self.config.get("date_columns", [])
        for col in date_columns:
            if col in df.columns:
                # Use dateutil.parser for flexible date parsing
                df[col] = df[col].apply(
                    lambda x: dateutil_parser.parse(str(x)) if pd.notna(x) else x
                )
                df[col] = pd.to_datetime(df[col])
        return df

    def _fill_missing(self, df: pd.DataFrame) -> pd.DataFrame:
        """Fill missing values in numeric columns."""
        numeric_cols = df.select_dtypes(include=[np.number]).columns

        if self.fill_strategy == "mean":
            df[numeric_cols] = df[numeric_cols].fillna(df[numeric_cols].mean())
        elif self.fill_strategy == "median":
            df[numeric_cols] = df[numeric_cols].fillna(df[numeric_cols].median())
        elif self.fill_strategy == "zero":
            df[numeric_cols] = df[numeric_cols].fillna(0)

        return df

    def _compute_statistics(self, df: pd.DataFrame) -> pd.DataFrame:
        """Add computed statistical columns."""
        numeric_cols = df.select_dtypes(include=[np.number]).columns

        if len(numeric_cols) > 0:
            # Use numpy for efficient numerical computation
            df["_row_mean"] = np.mean(df[numeric_cols].values, axis=1)
            df["_row_std"] = np.std(df[numeric_cols].values, axis=1)
            df["_row_max"] = np.max(df[numeric_cols].values, axis=1)

        return df

    def get_date_range(
        self, start: str, months: int
    ) -> tuple[datetime, datetime]:
        """Calculate a date range using dateutil's relativedelta."""
        start_date = dateutil_parser.parse(start)
        end_date = start_date + relativedelta(months=months)
        return start_date, end_date
