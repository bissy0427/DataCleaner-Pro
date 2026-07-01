import pandas as pd


class PandasEngine:

    @staticmethod
    def load(file):

        if file.name.endswith(".csv"):
            return pd.read_csv(file)

        elif file.name.endswith((".xlsx", ".xls")):
            return pd.read_excel(file)

        elif file.name.endswith(".json"):
            return pd.read_json(file)

        elif file.name.endswith(".parquet"):
            return pd.read_parquet(file)

        else:
            raise ValueError(
                f"Unsupported file format: {file.name}"
            )

    @staticmethod
    def get_engine_name():
        return "Pandas"