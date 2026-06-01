import pandas as pd


class DataCleanerAgent:
    def run(self, df: pd.DataFrame) -> dict:
        missing = df.isnull().sum()
        missing_pct = (missing / len(df) * 100).round(2)

        duplicates = df.duplicated().sum()

        column_types = {}
        for col in df.columns:
            if pd.api.types.is_numeric_dtype(df[col]):
                column_types[col] = "numeric"
            elif pd.api.types.is_datetime64_any_dtype(df[col]):
                column_types[col] = "datetime"
            else:
                try:
                    pd.to_datetime(df[col], format="mixed")
                    column_types[col] = "datetime"
                except (ValueError, TypeError):
                    column_types[col] = "categorical"

        cleaned_df = df.drop_duplicates()

        for col in cleaned_df.columns:
            if column_types[col] == "numeric":
                cleaned_df[col] = cleaned_df[col].fillna(cleaned_df[col].median())
            elif column_types[col] == "datetime":
                cleaned_df[col] = pd.to_datetime(cleaned_df[col], format="mixed", errors="coerce")
            else:
                cleaned_df[col] = cleaned_df[col].fillna("Unknown")

        summary = {
            "rows": len(cleaned_df),
            "columns": len(cleaned_df.columns),
            "column_names": list(cleaned_df.columns),
            "column_types": column_types,
            "missing_values": missing[missing > 0].to_dict(),
            "missing_pct": missing_pct[missing_pct > 0].to_dict(),
            "duplicates_removed": int(duplicates),
            "numeric_columns": [c for c, t in column_types.items() if t == "numeric"],
            "categorical_columns": [c for c, t in column_types.items() if t == "categorical"],
            "datetime_columns": [c for c, t in column_types.items() if t == "datetime"],
        }

        return {"cleaned_df": cleaned_df, "summary": summary}
