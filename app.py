import streamlit as st
import pandas as pd
import plotly.express as px
from orchestrator import run_pipeline

st.set_page_config(page_title="Auto-Analyst AI", page_icon="📊", layout="wide")

st.markdown("""
<style>
    .main-header { text-align: center; padding: 1rem 0; }
    .kpi-card {
        background: linear-gradient(135deg, #1e3a5f, #2d5a87);
        padding: 1.2rem;
        border-radius: 10px;
        color: white;
        text-align: center;
    }
    .kpi-card h3 { margin: 0; font-size: 0.85rem; opacity: 0.85; }
    .kpi-card h2 { margin: 0.3rem 0 0; font-size: 1.5rem; }
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-header">', unsafe_allow_html=True)
st.title("Auto-Analyst AI")
st.markdown("**Your AI-Powered Business Intelligence Assistant**")
st.markdown('</div>', unsafe_allow_html=True)

uploaded_file = st.file_uploader("Upload your CSV dataset", type=["csv"])

if uploaded_file:
    try:
        df = pd.read_csv(uploaded_file, encoding="utf-8")
    except UnicodeDecodeError:
        uploaded_file.seek(0)
        df = pd.read_csv(uploaded_file, encoding="latin-1")

    with st.expander("Dataset Preview", expanded=True):
        st.dataframe(df.head(20), use_container_width=True)
        col1, col2, col3 = st.columns(3)
        col1.metric("Rows", f"{len(df):,}")
        col2.metric("Columns", len(df.columns))
        col3.metric("Missing Values", int(df.isnull().sum().sum()))

    with st.spinner("Running AI analysis pipeline..."):
        results = run_pipeline(df)

    kpis = results["kpis"]
    cleaned_df = results["cleaned_df"]

    st.header("KPI Dashboard")
    cols = st.columns(4)
    kpi_display = []
    if "total_revenue" in kpis:
        kpi_display.append(("Total Revenue", f"${kpis['total_revenue']:,.0f}"))
    if "revenue_growth_pct" in kpis:
        kpi_display.append(("Revenue Growth", f"{kpis['revenue_growth_pct']:+.1f}%"))
    if "average_order_value" in kpis:
        kpi_display.append(("Avg Order Value", f"${kpis['average_order_value']:,.0f}"))
    if "total_transactions" in kpis:
        kpi_display.append(("Transactions", f"{kpis['total_transactions']:,}"))
    if "unique_customers" in kpis:
        kpi_display.append(("Customers", f"{kpis['unique_customers']:,}"))
    if "unique_products" in kpis:
        kpi_display.append(("Products", f"{kpis['unique_products']:,}"))

    for i, (label, value) in enumerate(kpi_display[:4]):
        with cols[i]:
            st.markdown(f"""
            <div class="kpi-card">
                <h3>{label}</h3>
                <h2>{value}</h2>
            </div>
            """, unsafe_allow_html=True)

    st.header("Charts")
    chart_col1, chart_col2 = st.columns(2)

    region_col = kpis.get("region_column")
    revenue_col = kpis.get("revenue_column")
    product_col = kpis.get("product_column")
    customer_col = kpis.get("customer_column")

    if region_col and revenue_col:
        with chart_col1:
            region_data = cleaned_df.groupby(region_col)[revenue_col].sum().reset_index()
            fig = px.bar(region_data, x=region_col, y=revenue_col,
                         title="Revenue by Region", color=revenue_col,
                         color_continuous_scale="Blues")
            fig.update_layout(showlegend=False)
            st.plotly_chart(fig, use_container_width=True)

    if product_col and revenue_col:
        with chart_col2:
            product_data = cleaned_df.groupby(product_col)[revenue_col].sum().nlargest(10).reset_index()
            fig = px.bar(product_data, x=revenue_col, y=product_col,
                         title="Top Products by Revenue", orientation="h",
                         color=revenue_col, color_continuous_scale="Greens")
            fig.update_layout(showlegend=False, yaxis={"categoryorder": "total ascending"})
            st.plotly_chart(fig, use_container_width=True)

    if customer_col and revenue_col:
        customer_data = cleaned_df.groupby(customer_col)[revenue_col].sum().nlargest(10).reset_index()
        fig = px.pie(customer_data, values=revenue_col, names=customer_col,
                     title="Top 10 Customer Distribution")
        st.plotly_chart(fig, use_container_width=True)

    st.header("AI-Generated Insights")
    tab1, tab2 = st.tabs(["Trend Analysis", "Strategic Recommendations"])
    with tab1:
        st.markdown(results["trends"])
    with tab2:
        st.markdown(results["strategy"])

    st.header("Executive Report")
    st.markdown(results["report"])

    st.download_button(
        label="Download Executive Report",
        data=results["report"],
        file_name="executive_report.md",
        mime="text/markdown",
    )
else:
    st.info("Upload a CSV file to begin analysis.")
    st.markdown("""
    ### Expected CSV Format
    Your CSV should contain business transaction data with columns like:
    - **Date** - Transaction date
    - **Revenue/Sales/Amount** - Financial values
    - **Customer** - Customer identifiers
    - **Product** - Product names or categories
    - **Region** - Geographic information
    """)
