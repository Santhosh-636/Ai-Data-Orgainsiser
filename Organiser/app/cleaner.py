import pandas as pd
import numpy as np
from fuzzywuzzy import fuzz

class DataCleaner:

    def __init__(self):
        pass

    def remove_duplicates(self, df):
        cleaned = df.drop_duplicates()
        return cleaned

    def fill_missing(self, df):
        for col in df.columns:
            if df[col].dtype == 'object':
                df[col] = df[col].fillna("Unknown")
            else:
                df[col] = df[col].fillna(df[col].median())
        return df

    def standardize_columns(self, df):
        df.columns = (
            df.columns
            .str.strip()
            .str.lower()
            .str.replace(" ", "_")
            .str.replace("-", "_")
        )
        return df

    def detect_similar_columns(self, df):
        columns = df.columns
        similar = []

        for i in range(len(columns)):
            for j in range(i+1, len(columns)):
                ratio = fuzz.ratio(columns[i], columns[j])
                if ratio > 80:
                    similar.append((columns[i], columns[j], ratio))

        return similar

    def clean_all(self, df):
        df = self.standardize_columns(df)
        df = self.fill_missing(df)
        df = self.remove_duplicates(df)
        return df
