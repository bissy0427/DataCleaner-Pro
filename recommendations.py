class RecommendationEngine:

    @staticmethod
    def generate(
        missing_report,
        duplicate_count,
        outlier_report,
        constant_columns
    ):

        recommendations = []

        # Missing values
        for col, row in missing_report.iterrows():

            if row["missing_count"] > 0:

                recommendations.append(
                    {
                        "column": col,
                        "issue": f"{row['missing_count']} missing values",
                        "recommendation":
                            "Use median for numeric data or mode for categorical data"
                    }
                )

        # Duplicates
        if duplicate_count > 0:

            recommendations.append(
                {
                    "column": "Dataset",
                    "issue": f"{duplicate_count} duplicate rows",
                    "recommendation":
                        "Remove duplicate records"
                }
            )

        # Outliers
        for col, count in outlier_report.items():

            if count > 0:

                recommendations.append(
                    {
                        "column": col,
                        "issue": f"{count} outliers detected",
                        "recommendation":
                            "Cap outliers using IQR limits"
                    }
                )

        # Constant columns
        for col in constant_columns:

            recommendations.append(
                {
                    "column": col,
                    "issue": "Constant column",
                    "recommendation":
                        "Remove column"
                }
            )

        return recommendations