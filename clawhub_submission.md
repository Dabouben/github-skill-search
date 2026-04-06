# ClawHub Skill Submission

## Skill Information

**Name**: github-skill-search  
**Version**: 1.0.0  
**Author**: 唐昊  
**License**: MIT  
**Category**: Tools / Discovery

## Description

自动搜索 GitHub 上的 OpenClaw skills，并提供详细分析：
- 优缺点分析
- 适用人群推荐
- 资源占用评估
- 维护活跃度检测

## Installation

```bash
pip install requests beautifulsoup4
```

## Usage

```bash
# Basic search
python scripts/search.py --query "AI agent"

# Search with minimum stars
python scripts/search.py -q "automation" --min-stars 1000

# Export report
python scripts/search.py -q "skill" --export report.md
```

## Files

- `SKILL.md` - Skill definition
- `scripts/search.py` - Main search script
- `requirements.txt` - Python dependencies
- `README.md` - Documentation
- `LICENSE` - MIT License

## Requirements

- Python 3.8+
- requests >= 2.31.0
- beautifulsoup4 >= 4.12.0

## GitHub Repository

https://github.com/yourusername/github-skill-search

## Demo Output

```
+----------------------------------------------------------------------+
| 1. crewAIInc/crewAI [Stars: 48,100]                                  |
+----------------------------------------------------------------------+
| [Desc] Multi-agent AI framework                                      |
| [Pros] Community recognized (10k+ stars), Very Active                |
| [For] Python developers, Production use, Enterprise                  |
| [Size] ~150MB (medium)                                               |
| [Activity] Very Active (updated within 7 days)                       |
+----------------------------------------------------------------------+
```

## Tags

- github
- search
- openclaw
- skill-discovery
- analysis
- automation

## Changelog

### v1.0.0 (2026-04-06)
- Initial release
- GitHub API integration
- Multi-dimensional analysis
- Markdown report export

---

**Submission Date**: 2026-04-06  
**Contact**: your-email@example.com
