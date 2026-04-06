---
name: github-skill-search
description: 搜索 GitHub 上的 OpenClaw skills，自动分析优缺点、适用人群和资源占用
homepage: https://github.com/yourusername/github-skill-search
metadata: { "openclaw": { "emoji": "🔍", "requires": { "pip": ["requests", "beautifulsoup4"] } } }
---

# GitHub Skill Search - GitHub 技能搜索

自动搜索 GitHub 上的 OpenClaw skills，并提供详细分析：优缺点、适用人群、资源占用等。

## 何时使用

✅ **USE this skill when:**

- 想要发现新的 OpenClaw skills
- 需要了解 skill 的详细信息
- 比较多个 similar skills
- 评估 skill 是否适合自己的需求

❌ **DON'T use this skill when:**

- 只需要安装已知 skill（用 `openclaw skills install`）
- 搜索非 OpenClaw 相关项目

## 安装依赖

```bash
pip install requests beautifulsoup4
```

## 基本用法

### 搜索热门 skills

```bash
python D:\skills\github-skill-search\scripts\search.py --query "AI agent"
```

### 分析特定 skill

```bash
python D:\skills\github-skill-search\scripts\analyze.py --repo joaomdmoura/crewAI
```

### 生成推荐报告

```bash
python D:\skills\github-skill-search\scripts\search.py --query "digital employee" --report
```

## 输出示例

```
🔍 搜索 "AI agent" 找到 15 个 skills

┌─────────────────────────────────────────────────────────────┐
│ 1. crewAI ⭐48.1k                                           │
├─────────────────────────────────────────────────────────────┤
│ ✅ 优点：独立框架、性能优秀、多 Agent 协作、文档完善          │
│ ❌ 缺点：学习曲线陡、配置复杂、中文社区小                    │
│ 👥 适合：企业级应用、多 Agent 场景、需要深度定制              │
│ 💾 占用：~150MB（安装后）                                   │
│ 📊 维护：非常活跃（10 天前更新）                             │
└─────────────────────────────────────────────────────────────┘
```

## 高级功能

### 按 Star 数筛选

```bash
python scripts\search.py --query "automation" --min-stars 1000
```

### 按更新时间筛选

```bash
python scripts\search.py --query "tool" --updated-within 30
```

### 导出为 Markdown

```bash
python scripts\search.py --query "skill" --export report.md
```

### 批量分析

```bash
python scripts\analyze.py --batch repos.txt --output analysis.md
```

## 配置

### 修改搜索源

编辑 `scripts\search.py`:

```python
SEARCH_SOURCES = [
    "github.com/search?q=openclaw+skill",
    "clawhub.com/skills",
    # 添加其他源
]
```

### 自定义分析维度

编辑 `scripts\analyzer.py`:

```python
ANALYSIS_DIMENSIONS = [
    "stars",
    "forks",
    "last_update",
    "issues_open",
    "contributors",
    # 添加其他维度
]
```

## API 限制

- GitHub API 未认证：60 次/小时
- GitHub API 认证后：5000 次/小时

设置 Token:

```bash
set GITHUB_TOKEN=your_token_here
```

## 输出字段说明

| 字段 | 说明 |
|------|------|
| ⭐ Stars | GitHub Star 数 |
| 🔧 Forks | Fork 数 |
| 📅 Updated | 最后更新时间 |
| ⚠️ Issues | 未关闭 Issue 数 |
| 👥 Contributors | 贡献者数量 |
| 💾 Size | 仓库大小/安装后占用 |
| 📊 Activity | 活跃度（高/中/低） |

## 相关技能

- `skill-vetter` - 技能安全审查
- `find-skill` - 技能发现
- `web-fetch-pro` - 网页内容抓取

---

**版本**: 1.0.0  
**最后更新**: 2026-04-06  
**作者**: 唐昊  
**许可证**: MIT
