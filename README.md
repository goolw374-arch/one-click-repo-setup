# RepoOneClick · 一键仓库配置 Skill

> 给历史遗留 GitHub 项目做“配置体检”：只读扫描 → 生成 `SETUP_PLAN.md` → 指导 AI 在沙箱里安装/测试 → 交 PR。

**Skill 名称：** `repo-oneclick`  
**仓库名建议：** `one-click-repo-setup`

---

## 它解决什么问题

很多老项目：

- README 只写“npm install”，但没写 Node 版本、环境变量、数据库；
- 有 `package.json` / `pyproject.toml`，但测试命令、构建命令散落在 CI；
- 没有 `.env.example`、Dockerfile、CI；
- 新人接手要花半天猜环境；
- AI 直接 `npm install` / `pip install` 有供应链风险。

RepoOneClick 把这件事标准化：

```text
只读扫描 → SETUP_PLAN.md → 人确认 → 沙箱执行 → 测试/构建 → PR
```

## 它不做什么

- ❌ 不是“保证所有旧项目都能一键跑起来”；
- ❌ 不自动执行未审计的 `postinstall` / `setup.py` / `make`；
- ❌ 不处理私有依赖、数据库、密钥；
- ❌ 不修业务代码；
- ❌ 不直接 push main。

---

## 安装

```bash
python -m venv .venv
.venv/bin/pip install -e .
```

> Windows 把 `bin/` 换成 `Scripts\`。

## 快速开始

### 只生成计划（安全默认）

```bash
oneclick --repo path/to/old-repo --out SETUP_PLAN.md
```

或不用安装：

```bash
python scripts/oneclick.py --repo path/to/old-repo --out SETUP_PLAN.md
```

打开 `SETUP_PLAN.md`，里面会有：

- 语言 / 包管理器；
- 测试 / 构建命令；
- `.env.example` 的键名（不读值）；
- Docker / CI 命令；
- 疑似硬编码密钥的路径；
- 需要人工确认的问题。

示例：[examples/SETUP_PLAN.example.md](examples/SETUP_PLAN.example.md)

### 一键安装 + 跑测试（隔离副本）

```bash
oneclick --repo path/to/old-repo --out SETUP_PLAN.md --auto
```

或：

```bash
python scripts/oneclick.py --repo path/to/old-repo --out SETUP_PLAN.md --auto
```

它会：

1. 复制仓库到临时目录（**不碰原仓库**）；
2. 复制时排除 `.git`、`node_modules`、`.venv*`、`.env`、`data/samples/private`、`data/synthetic`、`uploads`；
3. Node 默认 `npm install --ignore-scripts`；
4. Python 创建 `.venv-onboard` 并安装；
5. 跑测试/构建；
6. 写 `SETUP_RESULT.md`（命令、退出码、日志尾部）；
7. 清理临时目录（可 `--keep-workdir` 保留）。

安全默认：

- 不执行 npm 生命周期脚本（需要时加 `--allow-scripts`）；
- 不读/不复制 `.env`；
- 不 push；
- 原仓库不被修改。

---

## 给 AI 助手用

先读 [AGENTS.md](AGENTS.md)，再把 [PROMPTS.md](PROMPTS.md) 里的提示词贴给：

- Codex
- Claude Code
- Cursor
- DeepSeek Harness

核心提示词：

```text
先只读扫描这个仓库，生成 SETUP_PLAN.md。
不要执行安装脚本。
列出需要人工确认的环境变量/服务/私有依赖。
确认后，在隔离环境里安装、跑测试、跑构建。
最后给 diff、命令、失败项和风险，不要直接 push main。
```

---

## 工作流

```mermaid
flowchart LR
    R[Old repo] --> S[只读扫描]
    S --> P[SETUP_PLAN.md]
    P --> H[人工确认]
    H --> B[沙箱安装]
    B --> T[测试/构建]
    T --> D[失败定位]
    D --> PR[PR + 报告]
```

## 能自动化多少

| 环节 | 自动化 |
|---|---|
| 识别语言/包管理器/测试命令 | ✅ 高 |
| 生成 setup 计划 | ✅ 高 |
| 发现缺失 `.env` / CI / Docker | ✅ 高 |
| 沙箱安装 + 跑测试 | ✅ 中，需要权限 |
| 补 `.env.example` / AGENTS.md | ✅ 中 |
| 私有依赖/数据库/密钥 | ❌ 需要人 |
| 修业务代码 | ❌ 不应自动 |

---

## 目录

```text
one-click-repo-setup/
├─ README.md
├─ LICENSE
├─ CONTRIBUTING.md
├─ SECURITY.md
├─ CHANGELOG.md
├─ AGENTS.md
├─ SKILL.md
├─ PROMPTS.md
├─ pyproject.toml
├─ .github/workflows/ci.yml
├─ src/one_click_repo_setup/
│  ├─ __init__.py
│  └─ cli.py
├─ scripts/oneclick.py       # 不安装也能跑的兼容入口
├─ tests/test_oneclick.py
├─ docs/
│  ├─ usage.md
│  ├─ design.md
│  └─ safety.md
└─ examples/SETUP_PLAN.example.md
```

## 文档

- [使用](docs/usage.md)
- [设计](docs/design.md)
- [安全](SECURITY.md)
- [贡献](CONTRIBUTING.md)
- [变更](CHANGELOG.md)

## 来源

这套 Skill 从 [微法律智能体项目](https://github.com/goolw374-arch/micro-legal-agent) 的 `skills/repo-oneclick/` 抽出，独立维护。

## 联系

- 邮箱：**3201344892@qq.com**
- 欢迎一起维护：扫描规则、更多语言/包管理器、CI/Docker 检测、示例仓库。

## License

MIT
