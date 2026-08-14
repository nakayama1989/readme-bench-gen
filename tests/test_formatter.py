import unittest
from readme_bench_gen.formatter import BenchmarkFormatter

class TestBenchmarkFormatter(unittest.TestCase):
    def test_markdown_escaping(self):
        bad_str = "Model | Version <script>alert(1)</script>"
        escaped = BenchmarkFormatter.escape_markdown(bad_str)
        self.assertNotIn("<script>", escaped)
        self.assertIn("&#124;", escaped)
        self.assertIn("&lt;script&gt;", escaped)

    def test_table_generation(self):
        data = [
            {"Model": "Qwen3.5-4B", "Speed (tok/s)": "7.9", "TTFT (s)": "0.57"},
            {"Model": "Llama3-8B", "Speed (tok/s)": "4.2", "TTFT (s)": "1.20"}
        ]
        table = BenchmarkFormatter.json_to_markdown_table(data)
        self.assertIn("| Model | Speed (tok/s) | TTFT (s) |", table)
        self.assertIn("| Qwen3.5-4B | 7.9 | 0.57 |", table)

if __name__ == "__main__":
    unittest.main()
