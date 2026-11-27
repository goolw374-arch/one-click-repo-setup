"""兼容入口：不安装包也可以直接运行。

    python scripts/oneclick.py --repo path/to/repo --auto
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from one_click_repo_setup.cli import main  # noqa: E402

if __name__ == "__main__":
    raise SystemExit(main())
