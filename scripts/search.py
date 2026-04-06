# -*- coding: utf-8 -*-
"""
GitHub Skill Search - 主搜索脚本
自动查找热门 OpenClaw skills 并分析
"""
import requests
import json
import sys
import os
from datetime import datetime
from pathlib import Path

# GitHub API 配置
GITHUB_API = "https://api.github.com"
GITHUB_TOKEN = os.environ.get('GITHUB_TOKEN', None)

HEADERS = {
    'Accept': 'application/vnd.github.v3+json',
    'User-Agent': 'OpenClaw-Skill-Search'
}

if GITHUB_TOKEN:
    HEADERS['Authorization'] = f'token {GITHUB_TOKEN}'

class SkillSearcher:
    """GitHub Skill 搜索器"""
    
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update(HEADERS)
    
    def search_skills(self, query, min_stars=0, limit=10):
        """搜索 skills"""
        print(f"\n[Search] Searching for \"{query}\"...\n")
        
        # 搜索 GitHub 仓库
        search_url = f"{GITHUB_API}/search/repositories"
        params = {
            'q': f'{query} openclaw skill in:name,description,readme',
            'sort': 'stars',
            'order': 'desc',
            'per_page': min(limit, 100)
        }
        
        try:
            response = self.session.get(search_url, params=params, timeout=30)
            response.raise_for_status()
            data = response.json()
            
            results = []
            for repo in data.get('items', []):
                if repo['stargazers_count'] >= min_stars:
                    skill_info = self._analyze_repo(repo)
                    results.append(skill_info)
            
            return results
            
        except requests.exceptions.RequestException as e:
            print(f"❌ 搜索失败：{e}")
            return []
    
    def _analyze_repo(self, repo):
        """分析仓库信息"""
        return {
            'name': repo['full_name'],
            'description': repo.get('description', '无描述'),
            'stars': repo['stargazers_count'],
            'forks': repo['forks_count'],
            'issues': repo['open_issues_count'],
            'language': repo.get('language', 'Unknown'),
            'updated_at': repo['updated_at'],
            'created_at': repo['created_at'],
            'size': repo['size'],  # KB
            'contributors': repo.get('contributors_count', 'N/A'),
            'url': repo['html_url'],
            'topics': repo.get('topics', []),
        }
    
    def get_pros_cons(self, skill_info):
        """分析优缺点"""
        pros = []
        cons = []
        
        # Star 数分析
        stars = skill_info.get('stars', 0)
        if stars > 10000:
            pros.append("Community recognized (10k+ stars)")
        elif stars > 1000:
            pros.append("Good community recognition (1k+ stars)")
        elif stars < 100:
            cons.append("Low community recognition")
        
        # 更新频率分析
        updated = datetime.fromisoformat(skill_info['updated_at'].replace('Z', '+00:00'))
        days_since_update = (datetime.now(updated.tzinfo) - updated).days
        
        if days_since_update < 7:
            pros.append("维护非常活跃")
        elif days_since_update < 30:
            pros.append("维护活跃")
        elif days_since_update > 180:
            cons.append("超过 6 个月未更新")
        
        # Issue 分析
        if skill_info['issues'] > 50:
            cons.append(f"未解决问题较多（{skill_info['issues']}个）")
        elif skill_info['issues'] == 0:
            pros.append("无未解决问题")
        
        # 大小分析
        size_mb = skill_info['size'] / 1024
        if size_mb < 10:
            pros.append("轻量级")
        elif size_mb > 100:
            cons.append("体积较大")
        
        # Fork 数分析
        if skill_info['forks'] > 500:
            pros.append("社区贡献活跃")
        
        return pros, cons
    
    def get_target_audience(self, skill_info):
        """分析适合人群"""
        audiences = []
        
        # 根据语言和主题判断
        language = skill_info.get('language') or ''
        if 'python' in language.lower():
            audiences.append("Python 开发者")
        
        if any('enterprise' in t.lower() for t in skill_info['topics']):
            audiences.append("企业用户")
        
        if any('beginner' in t.lower() or 'tutorial' in t.lower() for t in skill_info['topics']):
            audiences.append("初学者")
        
        # 根据 Star 数判断
        if skill_info['stars'] > 5000:
            audiences.append("生产环境使用")
        elif skill_info['stars'] > 500:
            audiences.append("学习/实验")
        
        # 默认
        if not audiences:
            audiences.append("对该领域感兴趣的开发者")
        
        return audiences
    
    def estimate_install_size(self, skill_info):
        """估算安装后大小"""
        # GitHub 仓库大小（KB）
        repo_size_mb = skill_info['size'] / 1024
        
        # 安装后通常会膨胀 2-3 倍（依赖等）
        install_size_mb = repo_size_mb * 2.5
        
        if install_size_mb < 10:
            return f"~{install_size_mb:.0f}MB（轻量）"
        elif install_size_mb < 100:
            return f"~{install_size_mb:.0f}MB（中等）"
        else:
            return f"~{install_size_mb/1024:.1f}GB（较大）"
    
    def get_activity_level(self, skill_info):
        """判断活跃度"""
        updated = datetime.fromisoformat(skill_info['updated_at'].replace('Z', '+00:00'))
        days_since_update = (datetime.now(updated.tzinfo) - updated).days
        
        if days_since_update < 7:
            return "Very Active (updated within 7 days)"
        elif days_since_update < 30:
            return "Active (updated within 30 days)"
        elif days_since_update < 90:
            return "Moderate (updated within 90 days)"
        else:
            return "Low/Inactive (not updated in 90+ days)"
    
    def print_result(self, skill_info, index=1):
        """打印单个结果"""
        pros, cons = self.get_pros_cons(skill_info)
        audiences = self.get_target_audience(skill_info)
        install_size = self.estimate_install_size(skill_info)
        activity = self.get_activity_level(skill_info)
        
        print(f"+{'-' * 70}+")
        print(f"| {index}. {skill_info['name']} [Stars: {skill_info['stars']:,}]".ljust(72) + "|")
        print(f"+{'-' * 70}+")
        
        # 描述
        desc = skill_info['description'][:60] + "..." if len(skill_info['description']) > 60 else skill_info['description']
        print(f"| [Desc] {desc}".ljust(72) + "|")
        
        # 优点
        pros_str = ", ".join(pros[:3]) if pros else "No obvious pros"
        print(f"| [Pros] {pros_str}".ljust(72) + "|")
        
        # 缺点
        cons_str = ", ".join(cons[:2]) if cons else "No obvious cons"
        print(f"| [Cons] {cons_str}".ljust(72) + "|")
        
        # 适合人群
        aud_str = ", ".join(audiences[:3])
        print(f"| [For] {aud_str}".ljust(72) + "|")
        
        # 资源占用
        print(f"| [Size] {install_size}".ljust(72) + "|")
        
        # 活跃度
        print(f"| [Activity] {activity}".ljust(72) + "|")
        
        # 其他信息
        print(f"| [Forks] {skill_info['forks']:,} | [Issues] {skill_info['issues']} | [Updated] {skill_info['updated_at'][:10]}".ljust(72) + "|")
        
        print(f"+{'-' * 70}+")
        print()
    
    def export_report(self, results, output_file):
        """导出报告"""
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write("# GitHub Skill Search Report\n\n")
            f.write(f"搜索时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            f.write(f"共找到 {len(results)} 个 skills\n\n")
            
            for i, skill in enumerate(results, 1):
                pros, cons = self.get_pros_cons(skill)
                audiences = self.get_target_audience(skill)
                
                f.write(f"## {i}. {skill['name']}\n\n")
                f.write(f"- **Stars**: {skill['stars']:,}\n")
                f.write(f"- **Forks**: {skill['forks']:,}\n")
                f.write(f"- **Issues**: {skill['issues']}\n")
                f.write(f"- **语言**: {skill['language']}\n")
                f.write(f"- **更新**: {skill['updated_at'][:10]}\n")
                f.write(f"- **URL**: {skill['url']}\n\n")
                
                f.write("### 优点\n")
                for pro in pros:
                    f.write(f"- ✅ {pro}\n")
                f.write("\n")
                
                f.write("### 缺点\n")
                for con in cons:
                    f.write(f"- ❌ {con}\n")
                f.write("\n")
                
                f.write("### 适合人群\n")
                for aud in audiences:
                    f.write(f"- 👥 {aud}\n")
                f.write("\n---\n\n")
        
        print(f"[OK] Report exported to: {output_file}")


def main():
    import argparse
    
    parser = argparse.ArgumentParser(description='GitHub Skill Search')
    parser.add_argument('--query', '-q', required=True, help='搜索关键词')
    parser.add_argument('--min-stars', type=int, default=0, help='最小 Star 数')
    parser.add_argument('--limit', '-l', type=int, default=10, help='结果数量限制')
    parser.add_argument('--export', '-e', help='导出报告到文件')
    
    args = parser.parse_args()
    
    searcher = SkillSearcher()
    results = searcher.search_skills(args.query, args.min_stars, args.limit)
    
    if not results:
        print("[Error] No matching skills found")
        return
    
    print(f"[Success] Found {len(results)} skills\n")
    print("=" * 72)
    
    for i, result in enumerate(results, 1):
        searcher.print_result(result, i)
    
    if args.export:
        searcher.export_report(results, args.export)
    
    # 保存搜索历史
    history_file = Path(__file__).parent.parent / 'search_history.json'
    history = []
    if history_file.exists():
        with open(history_file, 'r', encoding='utf-8') as f:
            history = json.load(f)
    
    history.append({
        'query': args.query,
        'time': datetime.now().isoformat(),
        'results': len(results)
    })
    
    # 只保留最近 100 条
    history = history[-100:]
    
    with open(history_file, 'w', encoding='utf-8') as f:
        json.dump(history, f, ensure_ascii=False, indent=2)


if __name__ == "__main__":
    main()
