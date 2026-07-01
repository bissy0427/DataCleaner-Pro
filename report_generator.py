from datetime import datetime


class ReportGenerator:

    @staticmethod
    def create_report(
        profile,
        quality_score,
        cleaning_log
    ):

        report = f"""
DATA CLEANING REPORT
====================

Generated:
{datetime.now()}

PROFILE
-------
Rows: {profile['rows']}
Columns: {profile['columns']}
Missing Values: {profile['missing_values']}
Duplicates: {profile['duplicates']}

QUALITY SCORE
-------------
{quality_score}

CLEANING ACTIONS
----------------
"""

        for item in cleaning_log:
            report += f"\n✓ {item}"

        return report