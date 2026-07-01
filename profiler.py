import pandas as pd


class DataProfiler:

    def __init__(self, df):
        self.df = df

    def basic_info(self):
        return {
            "rows": self.df.shape[0],
            "columns": self.df.shape[1],
            "memory_usage_mb":
                round(self.df.memory_usage(deep=True).sum() / 1024**2, 2),
            "duplicates":
                int(self.df.duplicated().sum()),
            "missing_values":
                int(self.df.isnull().sum().sum())
        }

    def data_types(self):
        return self.df.dtypes.astype(str)

    def statistical_summary(self):
        return self.df.describe(include="all")

    def unique_values(self):
        return pd.DataFrame({
            "unique_count":
                self.df.nunique()
        })

    def missing_summary(self):
        missing = self.df.isnull().sum()

        return pd.DataFrame({
            "missing_count": missing,
            "missing_percentage":
                round((missing / len(self.df)) * 100, 2)
        })