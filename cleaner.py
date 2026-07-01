import pandas as pd
import numpy as np


class DataCleaner:

    def __init__(self, df):
        self.df = df.copy()

        self.cleaning_log = []

        self.metrics = {}

    # ========================================
    # PROFILE
    # ========================================

    def profile_data(self):

        return {
            "rows": self.df.shape[0],
            "columns": self.df.shape[1],
            "dtypes": self.df.dtypes.astype(str).to_dict(),
            "missing_values": int(
                self.df.isnull().sum().sum()
            ),
            "duplicates": int(
                self.df.duplicated().sum()
            )
        }

    # ========================================
    # MISSING VALUES
    # ========================================

    def check_missing_values(self):

        missing = self.df.isnull().sum()

        pct = (
            missing / len(self.df)
        ) * 100

        return pd.DataFrame({
            "missing_count": missing,
            "missing_pct": pct
        })

    def fill_missing_median(self):

        numeric_cols = self.df.select_dtypes(
            include=np.number
        ).columns

        for col in numeric_cols:

            count = self.df[col].isnull().sum()

            if count > 0:

                self.df[col] = self.df[col].fillna(
                    self.df[col].median()
                )

                self.cleaning_log.append(
                    f"Filled {count} missing values in {col}"
                )

    # ========================================
    # DUPLICATES
    # ========================================

    def detect_duplicates(self):

        dup = self.df.duplicated().sum()

        return {
            "duplicate_rows": int(dup)
        }

    def remove_duplicates(self):

        before = len(self.df)

        self.df = self.df.drop_duplicates()

        removed = before - len(self.df)

        self.cleaning_log.append(
            f"Removed {removed} duplicate rows"
        )

        return self.df

    # ========================================
    # OUTLIERS
    # ========================================

    def detect_outliers(self):

        results = {}

        numeric_cols = self.df.select_dtypes(
            include=np.number
        ).columns

        for col in numeric_cols:

            q1 = self.df[col].quantile(0.25)
            q3 = self.df[col].quantile(0.75)

            iqr = q3 - q1

            lower = q1 - (1.5 * iqr)
            upper = q3 + (1.5 * iqr)

            outliers = (
                (self.df[col] < lower) |
                (self.df[col] > upper)
            )

            results[col] = int(
                outliers.sum()
            )

        return results

    def cap_outliers(self):

        numeric_cols = self.df.select_dtypes(
            include=np.number
        ).columns

        for col in numeric_cols:

            q1 = self.df[col].quantile(0.25)
            q3 = self.df[col].quantile(0.75)

            iqr = q3 - q1

            lower = q1 - (1.5 * iqr)
            upper = q3 + (1.5 * iqr)

            count = (
                (self.df[col] < lower) |
                (self.df[col] > upper)
            ).sum()

            self.df[col] = np.clip(
                self.df[col],
                lower,
                upper
            )

            self.cleaning_log.append(
                f"Capped {count} outliers in {col}"
            )

    # ========================================
    # AUTO CLEAN
    # ========================================

    def auto_clean(self):

        self.metrics["rows_before"] = len(self.df)

        self.metrics["missing_before"] = (
            self.df.isnull().sum().sum()
        )

        self.metrics["duplicates_before"] = (
            self.df.duplicated().sum()
        )

        self.metrics["outliers_before"] = sum(
            self.detect_outliers().values()
        )

        self.remove_duplicates()

        self.fill_missing_median()

        self.cap_outliers()

        self.metrics["rows_after"] = len(self.df)

        self.metrics["missing_after"] = (
            self.df.isnull().sum().sum()
        )

        self.metrics["duplicates_after"] = (
            self.df.duplicated().sum()
        )

        self.metrics["outliers_after"] = sum(
            self.detect_outliers().values()
        )

        return self.df

    # ========================================
    # RESULTS
    # ========================================

    def get_cleaned_data(self):

        return self.df

    def get_cleaning_log(self):

        return self.cleaning_log

    def get_metrics(self):

        return self.metrics