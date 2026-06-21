<div align="center">

# Stargazer Atlas Skill

**用于构建隐私友好的 GitHub Stargazer 星图页面与 GitHub Pages 自动部署工作流的 Codex Skill。**

[![中文](https://img.shields.io/badge/中文-当前页面-41f2e6?style=for-the-badge)](#stargazer-atlas-skill)
[![English](https://img.shields.io/badge/English-Switch-ffb357?style=for-the-badge)](#english)

</div>

## 用途

`stargazer-atlas-skill` 将一次完整的 GitHub Star 用户星图制作流程沉淀为可复用 skill：抓取公开 stargazer 信息、只发布聚合统计、生成 `data.js`、提供静态星图模板、指导 GitHub Pages 自动刷新和部署，并提醒在 README 中回链星图页面。

适合这些场景：

- 给 GitHub 项目添加城市、高校、企业和国家/地区分布星图。
- 在个人主页或项目文档站下发布 `/ProjectName/` 静态星图页面。
- 让 GitHub Actions 定时刷新 stargazer 聚合数据。
- 避免把 raw GitHub login、头像、profile URL 或完整 profile JSON 发布到仓库。

## 目录结构

```text
stargazer-atlas-skill/
├── SKILL.md
├── agents/openai.yaml
├── scripts/
│   ├── build_stargazer_atlas.py
│   └── validate_atlas_output.py
├── references/atlas-workflow.md
└── assets/static-page-template/
    ├── index.html
    └── shield-check.svg
```

## 安装 / 使用

将本仓库放到 Codex 可读取的 skills 目录，或在提示词中显式引用本地路径：

```text
Use $stargazer-atlas-skill to build a privacy-preserving GitHub stargazer atlas for my repository.
```

单独运行数据生成脚本：

```bash
GITHUB_TOKEN=$(gh auth token) python3 scripts/build_stargazer_atlas.py \
  --repo OWNER/REPO \
  --output public/ProjectName/data.js
```

使用离线 fixture 测试：

```bash
python3 scripts/build_stargazer_atlas.py \
  --repo OWNER/REPO \
  --profiles-json /tmp/profiles.json \
  --generated-date 2026-06-21 \
  --output /tmp/data.js
```

验证输出：

```bash
python3 scripts/validate_atlas_output.py /tmp/data.js
```

## 隐私原则

- 发布的数据只包含聚合统计。
- 不发布 raw stargazer login 列表。
- 不发布头像 URL、GitHub profile URL、followers/following URL 或原始 profile JSON。
- 若需要调试 raw profile，只能在本地临时使用，不能提交到仓库。

## 验证命令

```bash
python3 /home/krico/.codex/skills/.system/skill-creator/scripts/quick_validate.py .
python3 scripts/build_stargazer_atlas.py --repo OWNER/REPO --profiles-json /tmp/profiles.json --output /tmp/data.js
python3 scripts/validate_atlas_output.py /tmp/data.js
```

---

<h2 id="english">English</h2>

<div align="center">

[![中文](https://img.shields.io/badge/中文-返回-41f2e6?style=for-the-badge)](#stargazer-atlas-skill)
[![English](https://img.shields.io/badge/English-Current-ffb357?style=for-the-badge)](#english)

</div>

## Purpose

`stargazer-atlas-skill` packages a reusable Codex workflow for building privacy-preserving GitHub stargazer atlas pages: fetch public stargazer metadata, publish only aggregate statistics, generate `data.js`, provide a static atlas page template, guide GitHub Pages refresh/deploy automation, and add README backlinks.

Use it when you want to:

- Add a city, school, company, and country distribution atlas to a GitHub project.
- Publish a static `/ProjectName/` atlas route under a personal site or documentation site.
- Refresh aggregate stargazer data from GitHub Actions.
- Avoid publishing raw GitHub logins, avatars, profile URLs, or profile JSON.

## Structure

```text
stargazer-atlas-skill/
├── SKILL.md
├── agents/openai.yaml
├── scripts/
│   ├── build_stargazer_atlas.py
│   └── validate_atlas_output.py
├── references/atlas-workflow.md
└── assets/static-page-template/
    ├── index.html
    └── shield-check.svg
```

## Install / Use

Place this repository in a Codex-readable skills directory, or explicitly reference its local path in your prompt:

```text
Use $stargazer-atlas-skill to build a privacy-preserving GitHub stargazer atlas for my repository.
```

Generate atlas data:

```bash
GITHUB_TOKEN=$(gh auth token) python3 scripts/build_stargazer_atlas.py \
  --repo OWNER/REPO \
  --output public/ProjectName/data.js
```

Run with an offline fixture:

```bash
python3 scripts/build_stargazer_atlas.py \
  --repo OWNER/REPO \
  --profiles-json /tmp/profiles.json \
  --generated-date 2026-06-21 \
  --output /tmp/data.js
```

Validate output:

```bash
python3 scripts/validate_atlas_output.py /tmp/data.js
```

## Privacy Rules

- Publish aggregate statistics only.
- Do not publish raw stargazer login lists.
- Do not publish avatar URLs, GitHub profile URLs, followers/following URLs, or raw profile JSON.
- Raw profile data may be used temporarily during local debugging only; never commit it.

## Validation

```bash
python3 /home/krico/.codex/skills/.system/skill-creator/scripts/quick_validate.py .
python3 scripts/build_stargazer_atlas.py --repo OWNER/REPO --profiles-json /tmp/profiles.json --output /tmp/data.js
python3 scripts/validate_atlas_output.py /tmp/data.js
```
