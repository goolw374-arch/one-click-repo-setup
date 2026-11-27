# 安全边界

## 默认

- 只读扫描；
- 不执行安装；
- 不读 `.env`；
- 不 push。

## `--auto`

- 在**临时副本**里执行；
- 不改原仓库；
- 默认 `npm install --ignore-scripts`；
- Python 建 `.venv-onboard`；
- 跑完清理。

## 已知风险

- 包管理器/测试命令仍在宿主机执行；
- Python `pip install` 可能执行构建后端；
- 旧仓库可能含恶意脚本；
- 私有依赖/数据库/密钥无法自动处理。

## 建议

- 高信任仓库再用 `--auto`；
- 不信任仓库只用计划模式；
- 需要更强隔离用 Docker/VM；
- 发现风险立即停止并报告。

## 报告

- 邮箱：**3201344892@qq.com**
- 标题：`[RepoOneClick Security] ...`
- 不要在公开 Issue 贴真实密钥。
