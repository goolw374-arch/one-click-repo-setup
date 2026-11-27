# Contributing

## 开发

```bash
python -m venv .venv
.venv/bin/pip install -e ".[dev]"
.venv/bin/python -m unittest discover -s tests -v
```

Windows 把 `bin/` 换成 `Scripts\`。

## 规则

- 扫描器保持**只读**；
- 新增语言/包管理器检测，必须配测试；
- 报告只写路径，不打印密钥值；
- `--auto` 只能在临时副本里执行；
- 不提交 `.env`、密钥、真实项目数据；
- PR 说明：改了什么、测试结果、风险。

## 新增一个检测器

1. 在 `src/one_click_repo_setup/cli.py` 加检测函数；
2. 在 `tests/test_oneclick.py` 加 fixture；
3. 更新 `README.md` / `docs/usage.md`；
4. 跑测试。

## 联系

- 邮箱：**3201344892@qq.com**
