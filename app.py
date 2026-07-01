import pandas as pd
import streamlit as st

from cleaner import DataCleaner
from profiler import DataProfiler
from validators import DataValidator
from report_generator import ReportGenerator

# ==================================================
# PAGE CONFIG
# ==================================================

st.set_page_config(
    page_title="DataCleaner Pro",
    page_icon="🧹",
    layout="wide"
)

st.title("🧹 DataCleaner Pro")
st.markdown(
    "Upload a dataset and automatically detect, summarize, and clean data-quality issues."
)

# ==================================================
# FILE UPLOADER
# ==================================================

uploaded_file = st.file_uploader(
    "Upload Dataset",
    type=["csv", "xlsx", "xls", "json", "parquet"]
)

if uploaded_file:

    try:

        # ==================================================
        # LOAD FILE
        # ==================================================

        filename = uploaded_file.name.lower()

        if filename.endswith(".csv"):
            df = pd.read_csv(uploaded_file)

        elif filename.endswith((".xlsx", ".xls")):
            df = pd.read_excel(uploaded_file)

        elif filename.endswith(".json"):
            df = pd.read_json(uploaded_file)

        elif filename.endswith(".parquet"):
            df = pd.read_parquet(uploaded_file)

        else:
            st.error("Unsupported file format.")
            st.stop()

        # ==================================================
        # INITIALIZE MODULES
        # ==================================================

        cleaner = DataCleaner(df)
        profiler = DataProfiler(df)
        validator = DataValidator(df)

        # ==================================================
        # DATASET OVERVIEW
        # ==================================================

        st.header("Dataset Overview")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("Rows", df.shape[0])

        with col2:
            st.metric("Columns", df.shape[1])

        with col3:
            st.metric(
                "Missing Values",
                int(df.isnull().sum().sum())
            )

        # ==================================================
        # DATA PREVIEW
        # ==================================================

        st.header("Dataset Preview")

        st.dataframe(
            df.head(20),
            use_container_width=True
        )

        # ==================================================
        # PROFILE
        # ==================================================

        st.header("Profile Summary")

        st.json(
            profiler.basic_info()
        )

        # ==================================================
        # MISSING VALUES
        # ==================================================

        st.header("Missing Values Report")

        st.dataframe(
            profiler.missing_summary(),
            use_container_width=True
        )

        # ==================================================
        # DUPLICATES
        # ==================================================

        st.header("Duplicate Analysis")

        st.write(
            cleaner.detect_duplicates()
        )

        # ==================================================
        # OUTLIERS
        # ==================================================

        st.header("Outlier Analysis")

        st.write(
            cleaner.detect_outliers()
        )

        # ==================================================
        # VALIDATION CHECKS
        # ==================================================

        st.header("Validation Results")

        st.write(
            "Constant Columns:",
            validator.detect_constant_columns()
        )

        st.write(
            "Numeric String Columns:",
            validator.detect_numeric_strings()
        )

        st.write(
            "Datetime String Columns:",
            validator.detect_datetime_strings()
        )

        # ==================================================
        # CLEAN DATASET
        # ==================================================

        if st.button("🚀 Run Auto Clean"):

            cleaner.auto_clean()

            cleaned_df = cleaner.get_cleaned_data()

            logs = cleaner.get_cleaning_log()

            metrics = cleaner.get_metrics()

            st.success(
                "Dataset cleaned successfully."
            )

            # ==========================================
            # CLEANING SUMMARY
            # ==========================================

            st.header("Cleaning Summary")

            c1, c2, c3 = st.columns(3)

            with c1:
                st.metric(
                    "Missing Values Fixed",
                    metrics["missing_before"]
                    - metrics["missing_after"]
                )

            with c2:
                st.metric(
                    "Duplicates Removed",
                    metrics["duplicates_before"]
                    - metrics["duplicates_after"]
                )

            with c3:
                st.metric(
                    "Outliers Treated",
                    metrics["outliers_before"]
                    - metrics["outliers_after"]
                )

            # ==========================================
            # CLEANING LOG
            # ==========================================

            st.header("Cleaning Actions")

            if logs:

                for item in logs:
                    st.success(item)

            else:
                st.info(
                    "No cleaning actions were required."
                )

            # ==========================================
            # CLEANED DATA PREVIEW
            # ==========================================

            st.header("Cleaned Dataset")

            st.dataframe(
                cleaned_df.head(20),
                use_container_width=True
            )

            # ==========================================
            # REPORT
            # ==========================================

            report = ReportGenerator.create_report(
                profile=cleaner.profile_data(),
                quality_score="N/A",
                cleaning_log=logs
            )

            st.header("Cleaning Report")

            st.text(report)

            st.download_button(
                label="📄 Download Report",
                data=report,
                file_name="cleaning_report.txt",
                mime="text/plain"
            )

            # ==========================================
            # DOWNLOADS
            # ==========================================

            st.header("Download Cleaned Dataset")

            csv_data = cleaned_df.to_csv(
                index=False
            )

            st.download_button(
                label="⬇️ Download CSV",
                data=csv_data,
                file_name="cleaned_dataset.csv",
                mime="text/csv"
            )

            json_data = cleaned_df.to_json(
                orient="records"
            )

            st.download_button(
                label="⬇️ Download JSON",
                data=json_data,
                file_name="cleaned_dataset.json",
                mime="application/json"
            )

    except Exception as e:

        st.error(
            f"Application Error: {str(e)}"
        )