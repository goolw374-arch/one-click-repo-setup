from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from one_click_repo_setup.cli import build_plan  # noqa: E402


class RepoOneClickTest(unittest.TestCase):
    def test_detects_node_and_python(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / "package.json").write_text(
                json.dumps({"scripts": {"build": "vite build", "test": "vitest"}}),
                encoding="utf-8",
            )
            (root / "pyproject.toml").write_text(
                '[project]\nname = "demo"\nrequires-python = ">=3.12"\n',
                encoding="utf-8",
            )
            (root / "tests").mkdir()
            (root / ".env.example").write_text("API_KEY=\nDB_URL=\n", encoding="utf-8")

            plan = build_plan(root)

            self.assertIn("Node 项目：是", plan)
            self.assertIn("Python 项目：是", plan)
            self.assertIn("npm run build", plan)
            self.assertIn("unittest", plan)
            self.assertIn("API_KEY", plan)
            self.assertIn("DB_URL", plan)

    def test_does_not_print_secret_value(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / "config.py").write_text(
                'KEY = "sk-abcdefghijklmnopqrstuvwxyz123456"\n',
                encoding="utf-8",
            )
            plan = build_plan(root)
            self.assertIn("疑似 OpenAI/DeepSeek key", plan)
            self.assertNotIn("sk-abcdefghijklmnopqrstuvwxyz123456", plan)


if __name__ == "__main__":
    unittest.main()
