from openai import OpenAI
from config import OPENAI_API_KEY, OPENAI_BASE_URL, OPENAI_MODEL
from prompts import STRATEGY_PROMPT


class StrategistAgent:
    def run(self, kpis: dict, trends: str) -> str:
        if not OPENAI_API_KEY:
            return self._fallback_strategy(kpis)

        client = OpenAI(api_key=OPENAI_API_KEY, base_url=OPENAI_BASE_URL)
        prompt = STRATEGY_PROMPT.format(kpis=str(kpis), trends=trends)

        response = client.chat.completions.create(
            model=OPENAI_MODEL,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.4,
            max_tokens=1500,
        )
        return response.choices[0].message.content

    def _fallback_strategy(self, kpis: dict) -> str:
        lines = ["## Strategic Recommendations (Auto-Generated)\n"]
        lines.append("### Risks")
        lines.append("- Revenue concentration in top customers")
        lines.append("- Limited geographic diversification\n")
        lines.append("### Opportunities")
        lines.append("- Expand into underperforming regions")
        lines.append("- Increase average order value through upselling\n")
        lines.append("### Recommended Actions")
        lines.append("1. Diversify customer base to reduce concentration risk")
        lines.append("2. Invest in top-performing product lines")
        lines.append("3. Develop region-specific growth strategies")
        return "\n".join(lines)
