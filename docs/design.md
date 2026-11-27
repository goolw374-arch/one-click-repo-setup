# 设计

## 目标

把“旧 GitHub 项目靠人肉猜环境”变成：

```text
只读扫描 → SETUP_PLAN.md → 人工确认 → 临时副本安装/测试 → SETUP_RESULT.md → PR
```

## 模块

```text
src/one_click_repo_setup/cli.py
├─ build_plan()        # 只读扫描，生成计划
├─ auto_run()          # 临时副本里安装/测试
├─ _node_auto_commands()
├─ _python_auto_commands()
└─ _write_result()
```

## 为什么复制到临时目录

- 不污染原仓库；
- 可以放心执行安装；
- 跑完删除；
- `--keep-workdir` 可保留排查。

## 复制时排除

- `.git`、`node_modules`、`.venv*`；
- `.env`；
- `data/samples/private`、`data/synthetic`；
- `uploads`。

## 为什么默认禁用生命周期脚本

`npm install` 会执行 `postinstall`，旧仓库可能含任意命令。  
默认 `--ignore-scripts`，需要时显式 `--allow-scripts`。

## 为什么不是 Docker-first

Docker 更安全，但很多旧仓库没有 Dockerfile。  
当前先做“临时副本 + venv/node_modules”，后续可加 Docker 模式。
