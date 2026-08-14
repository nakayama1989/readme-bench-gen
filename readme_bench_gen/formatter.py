import html
import json
from pathlib import Path
from typing import Dict, Any, List

class BenchmarkFormatter:
    @staticmethod
    def escape_markdown(text: str) -> str:
        """Escape special Markdown / HTML characters to prevent XSS injection in README tables."""
        escaped = html.escape(str(text))
        escaped = escaped.replace('|', '&#124;').replace('\n', ' ')
        return escaped

    @classmethod
    def json_to_markdown_table(cls, benchmark_data: List[Dict[str, Any]]) -> str:
        """Convert benchmark result dictionary list to a clean Markdown table."""
        if not benchmark_data:
            return "_No benchmark data available._"

        headers = list(benchmark_data[0].keys())
        clean_headers = [cls.escape_markdown(h) for h in headers]

        header_line = "| " + " | ".join(clean_headers) + " |"
        sep_line = "| " + " | ".join(["---"] * len(headers)) + " |"

        rows = []
        for item in benchmark_data:
            row_vals = [cls.escape_markdown(item.get(h, "")) for h in headers]
            rows.append("| " + " | ".join(row_vals) + " |")

        return "\n".join([header_line, sep_line] + rows)
