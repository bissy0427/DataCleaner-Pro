import pandas as pd


class FileManager:

    @staticmethod
    def load_file(uploaded_file):

        filename = uploaded_file.name.lower()

        if filename.endswith(".csv"):
            return pd.read_csv(uploaded_file)

        elif filename.endswith((".xlsx", ".xls")):
            return pd.read_excel(uploaded_file)

        elif filename.endswith(".json"):
            return pd.read_json(uploaded_file)

        elif filename.endswith(".parquet"):
            return pd.read_parquet(uploaded_file)

        raise ValueError(
            f"Unsupported file format: {filename}"
        )

    @staticmethod
    def save_csv(df, path):
        df.to_csv(path, index=False)

    @staticmethod
    def save_excel(df, path):
        df.to_excel(path, index=False)

    @staticmethod
    def save_json(df, path):
        df.to_json(
            path,
            orient="records"
        )

    @staticmethod
    def save_parquet(df, path):
        df.to_parquet(path, index=False)