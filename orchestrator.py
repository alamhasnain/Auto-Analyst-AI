import pandas as pd
from agents import (
    DataCleanerAgent,
    KPIGeneratorAgent,
    TrendFinderAgent,
    StrategistAgent,
    ReportWriterAgent,
)


def run_pipeline(df: pd.DataFrame) -> dict:
    cleaner = DataCleanerAgent()
    clean_result = cleaner.run(df)
    cleaned_df = clean_result["cleaned_df"]
    summary = clean_result["summary"]

    kpi_agent = KPIGeneratorAgent()
    kpis = kpi_agent.run(cleaned_df, summary)

    trend_agent = TrendFinderAgent()
    trends = trend_agent.run(summary, kpis)

    strategist = StrategistAgent()
    strategy = strategist.run(kpis, trends)

    writer = ReportWriterAgent()
    report = writer.run(summary, kpis, trends, strategy)

    return {
        "cleaned_df": cleaned_df,
        "summary": summary,
        "kpis": kpis,
        "trends": trends,
        "strategy": strategy,
        "report": report,
    }
