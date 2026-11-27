# AGENTS.md

> 给 Codex / Claude Code / Cursor / DeepSeek Harness 的项目说明。

## 项目

RepoOnboard：旧仓库配置 Skill。  
只读扫描旧 GitHub 项目，生成 `SETUP_PLAN.md`，指导 AI 在沙箱里安装/测试，最后交 PR。

## 命令

```bash
python scripts/repo_onboard.py --repo path/to/repo --out SETUP_PLAN.md
python scripts/repo_onboard.py --repo path/to/repo --out SETUP_PLAN.md --auto
python -m unittest discover -s tests -v
```

## 绝对不做

- 执行未审计的安装脚本；
- 读取/打印/提交 `.env`、密钥、真实合同；
- 直接 push main；
- 自动修改业务代码；
- 把扫描结果里的密钥值写进报告。

## 规则

- 扫描器保持只读；
- 新增检测规则必须配测试；
- 报告只写路径，不写密钥值；
- 所有执行步骤需要人工确认；
- 交付 PR + 报告。

## 读什么

1. `README.md`
2. `SKILL.md`
3. `PROMPTS.md`
