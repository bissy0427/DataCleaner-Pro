import os
import tempfile

from pandas_engine import PandasEngine
from polars_engine import PolarsEngine


class EngineSelector:
    """
    Select the appropriate processing engine
    based on uploaded file size.
    """

    PANDAS_LIMIT_MB = 500

    @classmethod
    def choose_engine(cls, uploaded_file):

        # Save temporarily to measure file size
        with tempfile.NamedTemporaryFile(delete=False) as temp:

            temp.write(uploaded_file.getbuffer())

            temp_path = temp.name

        try:

            size_mb = (
                os.path.getsize(temp_path)
                / (1024 * 1024)
            )

            if size_mb <= cls.PANDAS_LIMIT_MB:
                return PandasEngine()

            return PolarsEngine()

        finally:

            if os.path.exists(temp_path):
                os.remove(temp_path)