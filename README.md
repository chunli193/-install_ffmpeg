# 📦 FFmpeg安装执行脚本工具
**Windows 平台 FFmpeg 自动安装 + 环境变量配置工具**

[![Version](https://img.shields.io/badge/版本-v1.0.0-blue)](https://192.168.4.115:3200/用户名/ffmpeg-installer/releases/tag/v1.0.0)
[![Platform](https://img.shields.io/badge/平台-Windows-lightgrey)](https://192.168.4.115:3200/用户名/ffmpeg-installer/releases)

## ✨ 功能特性
- 一键安装 FFmpeg 完整套件（ffmpeg、ffprobe、ffplay）
- 自动执行下载并配置环境变量
## 🚀 快速安装
1. 前往 **Releases** 下载最新安装包：
   ```
   install_ffmpeg.exe
   ```
2. 右键管理员方式运行，按提示完成安装
3. 验证是否安装成功：
   ```bash
   ffmpeg -version
   ffprobe -version
   ```

## 📂 文件说明
| 文件 | 说明 |
| :--- | :--- |
| `ffmpeg.exe` | 视频/音频处理核心工具 |
| `ffprobe.exe` | 媒体信息分析工具 |
| `ffplay.exe` | 简易媒体播放器 |

## ⚠️ 使用须知
- 仅支持 **Windows 64位** 系统
- 安装路径默认：`C:\ffmpeg\bin`
- 如需卸载，直接删除安装目录并手动移除环境变量
- 请确保网络环境,能访问github便于抓取下载