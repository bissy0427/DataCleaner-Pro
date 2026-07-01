import polars as pl


class PolarsEngine:

    @staticmethod
    def load(uploaded_file):

        filename = uploaded_file.name.lower()

        if filename.endswith(".csv"):
            return pl.read_csv(uploaded_file)

        elif filename.endswith(".parquet"):
            return pl.read_parquet(uploaded_file)

        else:
            raise ValueError(
                f"Unsupported file type for Polars: {filename}"
            )

    @staticmethod
    def to_pandas(df):
        """
        Convert Polars DataFrame to Pandas.
        Useful because the rest of the application
        currently uses Pandas.
        """
        return df.to_pandas()

    @staticmethod
    def get_engine_name():
        return "Polars"