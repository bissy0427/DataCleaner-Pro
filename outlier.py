import numpy as np


class OutlierDetector:

    def __init__(self, df):
        self.df = df

    def iqr_outliers(self):

        results = {}

        numeric_cols = self.df.select_dtypes(
            include=np.number
        ).columns

        for col in numeric_cols:

            q1 = self.df[col].quantile(0.25)
            q3 = self.df[col].quantile(0.75)

            iqr = q3 - q1

            lower = q1 - 1.5 * iqr
            upper = q3 + 1.5 * iqr

            count = (
                (self.df[col] < lower)
                |
                (self.df[col] > upper)
            ).sum()

            results[col] = int(count)

        return results

    def cap_outliers(self):

        numeric_cols = self.df.select_dtypes(
            include=np.number
        ).columns

        for col in numeric_cols:

            q1 = self.df[col].quantile(0.25)
            q3 = self.df[col].quantile(0.75)

            iqr = q3 - q1

            lower = q1 - 1.5 * iqr
            upper = q3 + 1.5 * iqr

            self.df[col] = np.clip(
                self.df[col],
                lower,
                upper
            )

        return self.df