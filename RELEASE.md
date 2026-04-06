# 🚀 GitHub Release - github-skill-search

## 📦 发布信息

**版本**: v1.0.0  
**发布日期**: 2026-04-06  
**作者**: 唐昊

---

## ✨ 新功能

- 🔍 自动搜索 GitHub 上的 OpenClaw skills
- 📊 深度分析：优缺点、适合人群、资源占用
- 📈 活跃度检测：判断项目维护状态
- 📝 Markdown 报告导出
- 💾 搜索历史自动保存

---

## 🎯 功能特性

| 功能 | 说明 |
|------|------|
| 智能搜索 | 基于 GitHub API 的精准搜索 |
| 多维度分析 | Star 数、更新频率、Issue 数等 |
| 资源评估 | 估算安装后占用空间 |
| 人群匹配 | 自动判断适合的开发者和场景 |
| 报告导出 | 生成详细的 Markdown 分析报告 |

---

## 📋 安装方法

### 方法 1：克隆仓库

```bash
git clone https://github.com/yourusername/github-skill-search.git
cd github-skill-search
pip install -r requirements.txt
```

### 方法 2：OpenClaw 安装（推荐）

```bash
openclaw skills install github-skill-search
```

### 方法 3：PowerShell 一键安装

```powershell
powershell -ExecutionPolicy Bypass -File install.ps1
```

---

## 🚀 快速开始

### 基本搜索

```bash
python scripts/search.py --query "AI agent"
```

### 高级搜索

```bash
# 搜索高星项目
python scripts/search.py -q "automation" --min-stars 5000

# 导出报告
python scripts/search.py -q "openclaw" --export report.md
```

---

## 📊 输出示例

```
+----------------------------------------------------------------------+
| 1. crewAIInc/crewAI [Stars: 48,100]                                  |
+----------------------------------------------------------------------+
| [Desc] Multi-agent AI framework                                      |
| [Pros] Community recognized (10k+ stars), Very Active, Lightweight   |
| [Cons] No obvious cons                                               |
| [For] Python developers, Production use, Enterprise                  |
| [Size] ~150MB (medium)                                               |
| [Activity] Very Active (updated within 7 days)                       |
| [Forks] 6,555 | [Issues] 100 | [Updated] 2026-03-26                 |
+----------------------------------------------------------------------+
```

---

## 🔧 配置

### GitHub API Token

```bash
# Windows
set GITHUB_TOKEN=your_token_here

# Linux/Mac
export GITHUB_TOKEN=your_token_here
```

获取 Token: https://github.com/settings/tokens

---

## 📁 文件结构

```
github-skill-search/
├── SKILL.md              # OpenClaw 技能定义
├── README.md             # 详细文档
├── install.ps1           # PowerShell 安装脚本
├── requirements.txt      # Python 依赖
├── scripts/
│   └── search.py        # 主搜索脚本
└── reports/             # 导出的报告
```

---

## 🐛 已知问题

- 无认证 Token 时 API 限制为 60 次/小时
- 部分中文字符在 Windows 控制台可能显示异常

---

## 📝 更新日志

### v1.0.0 (2026-04-06)
- ✨ 初始版本发布
- 🔍 实现 GitHub 技能搜索
- 📊 实现多维度分析
- 📝 支持 Markdown 报告导出

---

##  许可证

MIT License

---

## 📮 反馈与支持

- 问题反馈：https://github.com/yourusername/github-skill-search/issues
- 讨论区：https://github.com/yourusername/github-skill-search/discussions

---

**Happy Searching! 🔍**
