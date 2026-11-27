# 使用

## 安装

```bash
python -m venv .venv
.venv/bin/pip install -e .
```

## 只生成计划

```bash
oneclick --repo path/to/repo --out SETUP_PLAN.md
```

或：

```bash
python scripts/oneclick.py --repo path/to/repo --out SETUP_PLAN.md
```

## 一键安装 + 测试

```bash
oneclick --repo path/to/repo --out SETUP_PLAN.md --auto
```

## 可选参数

| 参数 | 作用 |
|---|---|
| `--allow-scripts` | 允许 npm 生命周期脚本（默认禁用） |
| `--timeout 300` | 单条命令超时秒数 |
| `--keep-workdir` | 保留临时目录，便于排查 |

## 产物

- `SETUP_PLAN.md`：检测结果 + 建议；
- `SETUP_RESULT.md`：执行命令、退出码、日志尾部。

## 安全

- 默认不改原仓库；
- 不读 `.env`；
- 不 push；
- 高信任仓库再用 `--auto`。
