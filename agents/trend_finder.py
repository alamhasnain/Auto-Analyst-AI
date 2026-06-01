from openai import OpenAI
from config import OPENAI_API_KEY, OPENAI_BASE_URL, OPENAI_MODEL
from prompts import TREND_PROMPT


class TrendFinderAgent:
    def run(self, summary: dict, kpis: dict) -> str:
        if not OPENAI_API_KEY:
            return self._fallback_trends(kpis)

        client = OpenAI(api_key=OPENAI_API_KEY, base_url=OPENAI_BASE_URL)
        prompt = TREND_PROMPT.format(
            dataset_summary=str(summary),
            kpis=str(kpis),
        )

        response = client.chat.completions.create(
            model=OPENAI_MODEL,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.3,
            max_tokens=1500,
        )
        return response.choices[0].message.content

    def _fallback_trends(self, kpis: dict) -> str:
        lines = ["## Trend Analysis (Auto-Generated)\n"]
        if "revenue_growth_pct" in kpis:
            g = kpis["revenue_growth_pct"]
            direction = "growth" if g > 0 else "decline"
            lines.append(f"- Revenue shows {abs(g):.1f}% month-over-month {direction}")
        if "top_regions" in kpis:
            regions = kpis["top_regions"]
            top = list(regions.keys())[0] if regions else "N/A"
            lines.append(f"- Strongest region: {top}")
        if "top_products" in kpis:
            products = kpis["top_products"]
            top = list(products.keys())[0] if products else "N/A"
            lines.append(f"- Top performing product: {top}")
        return "\n".join(lines)
