<!-- study-only-notice -->
> [!IMPORTANT]
> **学习用途声明 / Study-Only Notice**
>
> 本仓库仅用于个人学习与记录，内容均为个人学习笔记，不构成正式文档或教学材料。如需使用、引用或转载，请先通过邮箱 **3201344892@qq.com** 联系我取得授权；**禁止将本仓库内容用于任何比赛、竞赛或类似活动**。详见 [NOTICE.md](NOTICE.md) 与 [LICENSE](LICENSE)。
>
> This repository is for personal study and note-taking only. All content is personal study notes, not official documentation or teaching material. Please contact **3201344892@qq.com** before using, quoting, or reposting any content. **Use in any competition, contest, or similar event is strictly prohibited.** See [NOTICE.md](NOTICE.md) and [LICENSE](LICENSE).

---

# RepoOneClick · 一键仓库配置 Skill

中文 | [English](./README.en.md)

> 一条命令扫描旧 GitHub 仓库，在隔离副本里安装依赖、跑测试并生成报告。

**Skill：** `repo-oneclick`  
**不读 `.env`、不改原仓库、不自动 push。**

---

## 解决什么问题

很多老项目：

- README 只写“npm install”，没写环境变量、测试命令；
- 依赖、CI、Docker、`.env.example` 缺失；
- 新人接手要花半天猜环境；
- AI 直接跑安装脚本有供应链风险。

RepoOneClick 把它变成：

```text
扫描 → SETUP_PLAN.md → 一键隔离安装/测试 → SETUP_RESULT.md
```

---

## 一键使用

```bash
pip install -e .
oneclick --repo path/to/old-repo --out SETUP_PLAN.md --auto
```

不安装也能跑：

```bash
python scripts/oneclick.py --repo path/to/old-repo --out SETUP_PLAN.md --auto
```

它会：

1. 复制仓库到临时目录；
2. 排除 `.git`、`node_modules`、`.venv*`、`.env`、`private`、`uploads`；
3. Node：`npm install --ignore-scripts`；
4. Python：创建 `.venv-onboard` 并安装；
5. 跑测试/构建；
6. 写 `SETUP_RESULT.md`；
7. 清理临时目录。

---

## 两种模式

| 模式 | 命令 | 作用 |
|---|---|---|
| 只扫描 | `oneclick --repo X --out SETUP_PLAN.md` | 生成计划，不执行 |
| 一键跑 | 加 `--auto` | 隔离副本里安装 + 测试 |

---

## 安全默认

- 默认禁用 npm 生命周期脚本；需要时加 `--allow-scripts`；
- 不读/不复制 `.env`；
- 不改原仓库；
- 不 push；
- 高信任仓库再用 `--auto`。

---

## 安装与测试

```bash
python -m venv .venv
.venv/bin/pip install -e ".[dev]"
.venv/bin/python -m unittest discover -s tests -v
```

Windows 把 `bin/` 换成 `Scripts\`。

当前 **2 个测试**，CI 在 `.github/workflows/ci.yml`。

---

## 文档

- [使用](docs/usage.md)
- [设计](docs/design.md)
- [安全](docs/safety.md)
- [贡献](CONTRIBUTING.md)
- [变更](CHANGELOG.md)

---

## 目录

```text
one-click-repo-setup/
├─ src/one_click_repo_setup/   # 核心代码
├─ scripts/oneclick.py         # 兼容入口
├─ tests/
├─ docs/
├─ examples/
├─ pyproject.toml
├─ .github/workflows/ci.yml
└─ SKILL.md / AGENTS.md / PROMPTS.md
```

---

## 联系

- 邮箱：**3201344892@qq.com**
- License：[保留所有权利](LICENSE)（详见 [NOTICE.md](NOTICE.md)）
