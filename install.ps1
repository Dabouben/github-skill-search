# GitHub Skill Search - 快速安装脚本

Write-Host "Installing github-skill-search skill..." -ForegroundColor Cyan

# 检查依赖
Write-Host "Checking dependencies..." -ForegroundColor Yellow
pip install requests beautifulsoup4 -q

# 验证安装
$scriptPath = "D:\skills\github-skill-search\scripts\search.py"
if (Test-Path $scriptPath) {
    Write-Host "Skill installed successfully!" -ForegroundColor Green
    Write-Host ""
    Write-Host "Usage:" -ForegroundColor Cyan
    Write-Host "  python $scriptPath --query `"your search`""
    Write-Host ""
    Write-Host "Examples:" -ForegroundColor Cyan
    Write-Host "  python $scriptPath -q `"AI agent`""
    Write-Host "  python $scriptPath -q `"automation`" --min-stars 1000"
    Write-Host "  python $scriptPath -q `"skill`" --export report.md"
} else {
    Write-Host "Error: Script not found!" -ForegroundColor Red
    exit 1
}
