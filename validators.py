import pandas as pd


class DataValidator:

    def __init__(self, df):
        self.df = df

    def detect_constant_columns(self):

        return [
            col
            for col in self.df.columns
            if self.df[col].nunique() <= 1
        ]

    def detect_high_cardinality(
        self,
        threshold=100
    ):

        return [
            col
            for col in self.df.columns
            if self.df[col].nunique() > threshold
        ]

    def detect_numeric_strings(self):

        results = []

        object_cols = self.df.select_dtypes(
            include="object"
        ).columns

        for col in object_cols:

            converted = pd.to_numeric(
                self.df[col],
                errors="coerce"
            )

            if converted.notna().mean() > 0.8:
                results.append(col)

        return results

    def detect_datetime_strings(self):

        results = []

        object_cols = self.df.select_dtypes(
            include="object"
        ).columns

        for col in object_cols:

            converted = pd.to_datetime(
                self.df[col],
                errors="coerce"
            )

            if converted.notna().mean() > 0.8:
                results.append(col)

        return results