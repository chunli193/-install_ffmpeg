<#
.SYNOPSIS
启动 FFmpeg 安装脚本
#>

# 切换到当前脚本所在目录
Set-Location -Path $PSScriptRoot

# 空行 + 提示信息
Write-Host "`nStarting program..." -ForegroundColor Cyan

# 运行 Python 脚本
python .\install_ffmpeg_v1.0.0.py

# 暂停窗口（按任意键继续）
Write-Host "`nPress any key to continue..." -ForegroundColor Yellow
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
