from openai import OpenAI
from config import OPENAI_API_KEY, OPENAI_BASE_URL, OPENAI_MODEL
from prompts import REPORT_PROMPT


class ReportWriterAgent:
    def run(self, summary: dict, kpis: dict, trends: str, strategy: str) -> str:
        if not OPENAI_API_KEY:
            return self._fallback_report(summary, kpis, trends, strategy)

        client = OpenAI(api_key=OPENAI_API_KEY, base_url=OPENAI_BASE_URL)
        prompt = REPORT_PROMPT.format(
            dataset_summary=str(summary),
            kpis=str(kpis),
            trends=trends,
            strategy=strategy,
        )

        response = client.chat.completions.create(
            model=OPENAI_MODEL,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.3,
            max_tokens=2500,
        )
        return response.choices[0].message.content

    def _fallback_report(self, summary: dict, kpis: dict, trends: str, strategy: str) -> str:
        report = "# Executive Business Intelligence Report\n\n"
        report += "## Executive Summary\n\n"
        report += f"Analysis of {summary['rows']:,} transactions across {summary['columns']} data dimensions. "
        if "total_revenue" in kpis:
            report += f"Total revenue: ${kpis['total_revenue']:,.2f}. "
        if "revenue_growth_pct" in kpis:
            report += f"Month-over-month growth: {kpis['revenue_growth_pct']:.1f}%.\n\n"

        report += "## Key Metrics\n\n"
        if "total_revenue" in kpis:
            report += f"- **Total Revenue:** ${kpis['total_revenue']:,.2f}\n"
        if "average_order_value" in kpis:
            report += f"- **Average Order Value:** ${kpis['average_order_value']:,.2f}\n"
        if "total_transactions" in kpis:
            report += f"- **Total Transactions:** {kpis['total_transactions']:,}\n"
        if "unique_customers" in kpis:
            report += f"- **Unique Customers:** {kpis['unique_customers']:,}\n"

        report += f"\n## Major Trends\n\n{trends}\n"
        report += f"\n## Strategic Analysis\n\n{strategy}\n"

        report += "\n## Next Steps\n\n"
        report += "1. Review findings with leadership team\n"
        report += "2. Prioritize quick-win opportunities\n"
        report += "3. Develop 90-day action plan\n"

        return report
