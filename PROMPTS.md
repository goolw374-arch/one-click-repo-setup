# 提示词：把旧仓库交给 AI

## 1. 只读扫描

```text
你是 RepoOnboard 助手。先读 AGENTS.md、SKILL.md。

目标：对仓库 <path/url> 做只读配置扫描，不执行任何安装脚本。

步骤：
1. 列出项目结构、语言、包管理器；
2. 运行 python scripts/repo_onboard.py --repo <path> --out SETUP_PLAN.md；
3. 阅读 README / CI / Dockerfile / .env.example；
4. 输出需要人工确认的问题。

禁止：
- 不执行 npm install / pip install / make / postinstall；
- 不读取或打印 .env 的值；
- 不修改仓库文件，除了生成 SETUP_PLAN.md。

输出：检测结果、计划、需要我确认的 3–5 个问题。
```

## 2. 一键沙箱执行

```text
SETUP_PLAN.md 已确认。现在执行：

python scripts/repo_onboard.py --repo <path> --out SETUP_PLAN.md --auto

要求：
1. 只在临时副本里安装/测试，不碰原仓库；
2. 默认 --ignore-scripts；不要自动加 --allow-scripts；
3. 不读取/复制 .env；
4. 不 push；
5. 读 SETUP_RESULT.md，只定位失败，不改业务代码。

完成后输出：命令、退出码、失败原因、下一步建议。
```

## 3. 交付 PR

```text
根据扫描和执行结果，生成一份最小 PR：

- 新增/更新 .env.example（只放键名和示例值）；
- 新增/更新 AGENTS.md（给后续 AI 的约束）；
- 可选：bootstrap.sh / bootstrap.ps1；
- 不改业务代码；
- 不提交 .env、密钥、真实数据。

输出：diff 说明、测试结果、风险、需要人工确认的项。
不要直接 push main。
```

## 4. 批量扫描

```text
我有一个仓库列表。对每个仓库只做只读扫描，输出：
- 技术栈；
- 缺失的 .env/CI/Docker；
- 测试命令；
- 需要人工确认的问题。

不要执行安装，不要修改任何仓库。
最后给我一个按“配置债严重程度”排序的表。
```
