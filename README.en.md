<!-- study-only-notice -->
> [!IMPORTANT]
> **学习用途声明 / Study-Only Notice**
>
> 本仓库仅用于个人学习与记录，内容均为个人学习笔记，不构成正式文档或教学材料。如需使用、引用或转载，请先通过邮箱 **3201344892@qq.com** 联系我取得授权；**禁止将本仓库内容用于任何比赛、竞赛或类似活动**。详见 [NOTICE.md](NOTICE.md) 与 [LICENSE](LICENSE)。
>
> This repository is for personal study and note-taking only. All content is personal study notes, not official documentation or teaching material. Please contact **3201344892@qq.com** before using, quoting, or reposting any content. **Use in any competition, contest, or similar event is strictly prohibited.** See [NOTICE.md](NOTICE.md) and [LICENSE](LICENSE).

---

# RepoOneClick · One-Command Repo Setup Skill

> One command scans an old repository, installs dependencies in an isolated copy, runs tests, and produces a report.

**GitHub repo:** `one-click-repo-setup`
**Skill name:** `repo-oneclick`

中文版见 [README.md](./README.md)。

---

## The problem it solves

Plenty of old projects look like this:

- The README says "npm install" and nothing about Node version, environment variables, or the database;
- `package.json` / `pyproject.toml` exists, but test and build commands are buried in CI;
- There is no `.env.example`, no Dockerfile, no CI;
- A new maintainer spends half a day guessing the environment;
- Pointing an AI at the repo and letting it run `npm install` / `pip install` is a supply-chain risk.

RepoOneClick standardizes the procedure:

```text
read-only scan → SETUP_PLAN.md → human confirms → sandboxed install → test/build → PR
```

## What it does not do

- ❌ It does not "guarantee any old project runs with one command";
- ❌ It never auto-executes unaudited `postinstall` / `setup.py` / `make`;
- ❌ It does not handle private dependencies, databases, or secrets;
- ❌ It does not fix business code;
- ❌ It never pushes to `main`.

---

## Install

```bash
python -m venv .venv
.venv/bin/pip install -e .
```

> On Windows, replace `bin/` with `Scripts\`.

## Quick start

### Generate the plan only (safe default)

```bash
oneclick --repo path/to/old-repo --out SETUP_PLAN.md
```

Or without installing:

```bash
python scripts/oneclick.py --repo path/to/old-repo --out SETUP_PLAN.md
```

Open `SETUP_PLAN.md` and you get:

- Language / package manager;
- Test / build commands;
- Key names in `.env.example` (values are never read);
- Docker / CI commands;
- Paths that look like hard-coded secrets;
- Questions that need a human to answer.

Example: [examples/SETUP_PLAN.example.md](examples/SETUP_PLAN.example.md)

### Install + run tests in one go (isolated copy)

```bash
oneclick --repo path/to/old-repo --out SETUP_PLAN.md --auto
```

Or:

```bash
python scripts/oneclick.py --repo path/to/old-repo --out SETUP_PLAN.md --auto
```

What happens:

1. The repo is copied to a temporary directory (**your original repo is never touched**);
2. The copy excludes `.git`, `node_modules`, `.venv*`, `.env`, `data/samples/private`, `data/synthetic`, `uploads`;
3. Node uses `npm install --ignore-scripts` by default;
4. Python creates `.venv-onboard` and installs into it;
5. Tests / build are executed;
6. `SETUP_RESULT.md` is written (commands, exit codes, log tails);
7. The temporary directory is cleaned up (keep it with `--keep-workdir`).

Safe defaults:

- No npm lifecycle scripts (opt in with `--allow-scripts`);
- `.env` is never read or copied;
- No push;
- The original repository is not modified.

---

## Using it with an AI assistant

Read [AGENTS.md](AGENTS.md) first, then paste the prompt from [PROMPTS.md](PROMPTS.md) into:

- Codex
- Claude Code
- Cursor
- DeepSeek Harness

Core prompt:

```text
First do a read-only scan of this repository and produce SETUP_PLAN.md.
Do not run any install scripts.
List the environment variables / services / private dependencies that need human confirmation.
After confirmation, install, run tests, and run the build inside an isolated environment.
Finally give me the diff, the commands, the failures, and the risks. Do not push to main.
```

---

## Workflow

```mermaid
flowchart LR
    R[Old repo] --> S[Read-only scan]
    S --> P[SETUP_PLAN.md]
    P --> H[Human confirms]
    H --> B[Sandboxed install]
    B --> T[Test / build]
    T --> D[Locate failures]
    D --> PR[PR + report]
```

## How much can be automated

| Step | Automation |
|---|---|
| Detect language / package manager / test commands | ✅ High |
| Generate the setup plan | ✅ High |
| Detect missing `.env` / CI / Docker | ✅ High |
| Sandboxed install + run tests | ✅ Medium, needs permission |
| Fill in `.env.example` / AGENTS.md | ✅ Medium |
| Private dependencies / database / secrets | ❌ Needs a human |
| Fix business code | ❌ Should not be automated |

---

## Layout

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
├─ scripts/oneclick.py       # runnable without installing
├─ tests/test_oneclick.py
├─ docs/
│  ├─ usage.md
│  ├─ design.md
│  └─ safety.md
└─ examples/SETUP_PLAN.example.md
```

## Docs

- [Usage](docs/usage.md)
- [Design](docs/design.md)
- [Security](SECURITY.md)
- [Contributing](CONTRIBUTING.md)
- [Changelog](CHANGELOG.md)

## Origin

This skill was extracted from `skills/repo-oneclick/` in the [micro-legal-agent project](https://github.com/goolw374-arch/micro-legal-agent) and is now maintained separately.

## Contact

- Email: **3201344892@qq.com**
- Contributions welcome: scan rules, more languages / package managers, CI / Docker detection, sample repositories.

## License

All rights reserved. See [LICENSE](./LICENSE) and [NOTICE.md](./NOTICE.md).
