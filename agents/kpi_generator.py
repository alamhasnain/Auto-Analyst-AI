import pandas as pd


class KPIGeneratorAgent:
    def run(self, df: pd.DataFrame, summary: dict) -> dict:
        kpis = {}
        numeric_cols = summary["numeric_columns"]
        categorical_cols = summary["categorical_columns"]

        revenue_col = self._find_column(df, ["revenue", "sales", "amount", "total", "price"])
        quantity_col = self._find_column(df, ["quantity", "qty", "units", "count"])
        customer_col = self._find_column(df, ["customer", "client", "buyer", "account"])
        product_col = self._find_column(df, ["product", "item", "sku", "name"])
        region_col = self._find_column(df, ["region", "area", "territory", "country", "city", "state", "location"])
        date_col = self._find_column(df, ["date", "order_date", "transaction_date", "created"])

        if revenue_col:
            kpis["total_revenue"] = float(df[revenue_col].sum())
            kpis["average_order_value"] = float(df[revenue_col].mean())
            kpis["median_order_value"] = float(df[revenue_col].median())
            kpis["max_order"] = float(df[revenue_col].max())
            kpis["min_order"] = float(df[revenue_col].min())

        if revenue_col and date_col:
            df_sorted = df.copy()
            df_sorted[date_col] = pd.to_datetime(df_sorted[date_col], format="mixed", errors="coerce")
            df_sorted = df_sorted.dropna(subset=[date_col])
            if len(df_sorted) > 0:
                monthly = df_sorted.set_index(date_col).resample("ME")[revenue_col].sum()
                if len(monthly) >= 2:
                    last = monthly.iloc[-1]
                    prev = monthly.iloc[-2]
                    if prev > 0:
                        kpis["revenue_growth_pct"] = round((last - prev) / prev * 100, 2)

        if customer_col and revenue_col:
            top_customers = df.groupby(customer_col)[revenue_col].sum().nlargest(5)
            kpis["top_customers"] = top_customers.to_dict()
            kpis["unique_customers"] = int(df[customer_col].nunique())

        if product_col and revenue_col:
            top_products = df.groupby(product_col)[revenue_col].sum().nlargest(5)
            kpis["top_products"] = top_products.to_dict()
            kpis["unique_products"] = int(df[product_col].nunique())

        if region_col and revenue_col:
            top_regions = df.groupby(region_col)[revenue_col].sum().nlargest(5)
            kpis["top_regions"] = top_regions.to_dict()

        kpis["total_transactions"] = len(df)
        kpis["revenue_column"] = revenue_col
        kpis["customer_column"] = customer_col
        kpis["product_column"] = product_col
        kpis["region_column"] = region_col
        kpis["date_column"] = date_col

        return kpis

    def _find_column(self, df: pd.DataFrame, keywords: list[str]) -> str | None:
        for col in df.columns:
            for kw in keywords:
                if kw in col.lower():
                    return col
        return None
