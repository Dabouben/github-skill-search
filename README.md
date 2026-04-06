# GitHub Skill Search 🔍

> 自动搜索 GitHub 上的 OpenClaw skills，并提供详细分析：优缺点、适用人群、资源占用

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)

---

## ✨ 功能特性

- 🔍 **智能搜索** - 搜索 GitHub 上的 OpenClaw skills
- 📊 **深度分析** - 自动分析优缺点、适合人群
- 💾 **资源评估** - 估算安装后占用空间
- 📈 **活跃度检测** - 判断项目维护状态
- 📝 **报告导出** - 生成 Markdown 格式报告

---

## 🚀 快速开始

### 安装

```bash
# 克隆技能
git clone https://github.com/yourusername/github-skill-search.git
cd github-skill-search

# 安装依赖
pip install -r requirements.txt
```

### 基本使用

```bash
# 搜索 AI 相关的 skills
python scripts/search.py --query "AI agent"

# 搜索至少 1000 星的 skills
python scripts/search.py --query "automation" --min-stars 1000

# 导出报告
python scripts/search.py --query "skill" --export report.md
```

---

## 📖 使用说明

### 搜索参数

| 参数 | 说明 | 默认值 |
|------|------|--------|
| `--query, -q` | 搜索关键词（必填） | - |
| `--min-stars` | 最小 Star 数 | 0 |
| `--limit, -l` | 结果数量限制 | 10 |
| `--export, -e` | 导出报告文件路径 | 不导出 |

### 示例

```bash
# 搜索数字员工相关
python scripts/search.py -q "digital employee" -l 5

# 搜索高星自动化工具
python scripts/search.py -q "automation" --min-stars 5000 -l 20

# 导出详细报告
python scripts/search.py -q "openclaw" --export openclaw_skills.md
```

---

## 📋 输出示例

```
🔍 搜索 "AI agent"...

┌─────────────────────────────────────────────────────────────┐
│ 1. joaomdmoura/crewAI ⭐48,100  │
├─────────────────────────────────────────────────────────────┤
│ 📝 多 AI Agent 编排框架                                    │
│ ✅ 优点：社区认可度高（⭐10k+）、维护非常活跃、轻量级      │
│ ❌ 缺点：暂无明显缺点                                      │
│ 👥 适合：Python 开发者、生产环境使用、企业用户             │
│ 💾 占用：~150MB（中等）                                    │
│ 📊 维护：🔥 非常活跃                                       │
│ 🔧 Forks: 6,555  │  ⚠️ Issues: 100  │  📅 更新：2026-03-26 │
└─────────────────────────────────────────────────────────────┘
```

---

## 🔧 配置

### GitHub API Token

未认证时 API 限制为 60 次/小时，建议配置 Token：

```bash
# Windows
set GITHUB_TOKEN=your_token_here

# Linux/Mac
export GITHUB_TOKEN=your_token_here
```

获取 Token: https://github.com/settings/tokens

---

## 📊 分析维度

### 优点检测
- ⭐ Star 数（社区认可度）
- 📅 更新频率（维护活跃度）
- 🔧 Fork 数（社区贡献）
- ⚠️ Issue 数（问题解决）
- 💾 仓库大小（轻量级）

### 缺点检测
- 低 Star 数
- 长时间未更新
- 大量未解决问题
- 体积过大

### 适合人群判断
- 编程语言
- 项目主题标签
- Star 数级别
- 文档完善程度

---

## 📁 项目结构

```
github-skill-search/
├── SKILL.md                 # OpenClaw 技能定义
├── README.md                # 本文件
├── requirements.txt         # Python 依赖
├── scripts/
│   ├── search.py           # 主搜索脚本
│   └── analyze.py          # 深度分析脚本（TODO）
├── search_history.json      # 搜索历史（自动生成）
└── reports/                 # 导出的报告
    └── *.md
```

---

## 🛠️ 开发

### 添加新的分析维度

编辑 `scripts/search.py`:

```python
def get_pros_cons(self, skill_info):
    pros = []
    cons = []
    
    # 添加你的自定义逻辑
    if skill_info['custom_metric'] > threshold:
        pros.append("自定义优点")
    
    return pros, cons
```

### 添加新的数据源

```python
SEARCH_SOURCES = [
    "github.com/search?q=openclaw+skill",
    "clawhub.com/skills",
    # 添加你的数据源
]
```

---

## 📝 搜索历史

搜索记录会自动保存在 `search_history.json`，格式：

```json
[
  {
    "query": "AI agent",
    "time": "2026-04-06T15:50:00",
    "results": 15
  }
]
```

---

## ⚠️ 注意事项

1. **API 限制**: GitHub API 未认证时 60 次/小时
2. **网络**: 需要能访问 GitHub
3. **准确性**: 资源占用为估算值，实际可能有所不同

---

##  许可证

MIT License - 详见 [LICENSE](LICENSE)

---

##  致谢

- [OpenClaw](https://github.com/openclaw/openclaw) - AI 助手框架
- [GitHub API](https://docs.github.com/en/rest) - 数据源

---

## 📮 联系方式

- 作者：唐昊
- 创建时间：2026-04-06
- 问题反馈：https://github.com/yourusername/github-skill-search/issues

---

**Happy Searching! 🔍**
