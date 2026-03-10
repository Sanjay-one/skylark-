import re
import pandas as pd
try:
    from .data_utils import load_board_data
except ImportError:
    from data_utils import load_board_data


class BITextAgent:
    def __init__(self, monday_client=None):
        self.client = monday_client
        self.work_orders = load_board_data("work_orders", monday_client)
        self.deals = load_board_data("deals", monday_client)

    def answer(self, query: str) -> str:
        q = query.lower()
        if "pipeline" in q or "deal" in q:
            return self._answer_pipeline(q)
        if "revenue" in q:
            return self._answer_revenue(q)
        return "Sorry, I don't know how to answer that yet."

    def _answer_pipeline(self, q: str) -> str:
        # simple keyword filters: e.g. energy sector, this quarter
        try:
            df = self.deals.copy()
            # look for any sector keywords in query
            sectors = ["mining", "powerline", "tender", "renewables", "dsp", "railways", "construction", "security", "aviation", "manufacturing"]
            for sector in sectors:
                if sector in q:
                    for col in df.columns:
                        if "sector" in col.lower():
                            df = df[df[col].astype(str).str.contains(sector, na=False, case=False)]
                            break
                    break
            total = len(df)
            return f"Found {total} deals matching your criteria."
        except Exception as e:
            return f"Error processing pipeline query: {str(e)}"

    def _answer_revenue(self, q: str) -> str:
        try:
            df = self.deals.copy()
            if "sector" in q:
                for col in df.columns:
                    if "sector" in col:
                        m = re.search(r"sector\s+for\s+(\w+)", q)
                        if m:
                            sec = m.group(1)
                            df = df[df[col].astype(str).str.contains(sec, na=False)]
                        break
            if "revenue" in df.columns:
                total = pd.to_numeric(df["revenue"], errors="coerce").sum()
                return f"Estimated revenue is ${total:,.2f}."
            return "No revenue data available."
        except Exception as e:
            return f"Error processing revenue query: {str(e)}"
