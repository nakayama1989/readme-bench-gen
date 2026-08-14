import argparse
import json
import sys
from pathlib import Path
from .formatter import BenchmarkFormatter

def main():
    parser = argparse.ArgumentParser(
        description="readme-bench-gen: Generate clean, safe Markdown benchmark tables for GitHub READMEs."
    )
    parser.add_argument("json_file", help="Path to benchmark JSON results file")
    parser.add_argument("-o", "--output", help="Path to output Markdown file (default: stdout)")
    args = parser.parse_args()

    json_path = Path(args.json_file).resolve()
    if not json_path.exists():
        print(f"Error: JSON file '{json_path}' not found.", file=sys.stderr)
        sys.exit(1)

    try:
        content = json_path.read_text(encoding="utf-8")
        data = json.loads(content)

        if isinstance(data, dict) and "results" in data:
            data = data["results"]
        if not isinstance(data, list):
            data = [data]

        table_md = BenchmarkFormatter.json_to_markdown_table(data)

        if args.output:
            out_path = Path(args.output).resolve()
            out_path.write_text(table_md, encoding="utf-8")
            print(f"Benchmark Markdown table saved to: {out_path}")
        else:
            print(table_md)
    except Exception as e:
        print(f"Error generating benchmark table: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
