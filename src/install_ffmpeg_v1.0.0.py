import os
import subprocess
import urllib.request
import zipfile
import shutil
import sys

FFMPEG_URL = "https://www.gyan.dev/ffmpeg/builds/ffmpeg-release-essentials.zip"
FFMPEG_ZIP = os.path.join(os.path.expanduser("~"), "Downloads", "ffmpeg-release-essentials.zip")
FFMPEG_DIR = r"C:\ffmpeg"

def check_ffmpeg():
    try:
        result = subprocess.run(["ffmpeg", "-version"], capture_output=True, text=True, shell=True)
        return result.returncode == 0
    except FileNotFoundError:
        return False

def download_ffmpeg():
    print(f"正在下载 ffmpeg... URL: {FFMPEG_URL}")
    urllib.request.urlretrieve(FFMPEG_URL, FFMPEG_ZIP)
    print(f"下载完成: {FFMPEG_ZIP}")
    return FFMPEG_ZIP

def extract_ffmpeg(zip_path):
    print(f"正在解压到 {FFMPEG_DIR}...")
    with zipfile.ZipFile(zip_path, 'r') as zip_ref:
        zip_ref.extractall(FFMPEG_DIR)
    
    extracted_folder = None
    for item in os.listdir(FFMPEG_DIR):
        item_path = os.path.join(FFMPEG_DIR, item)
        if os.path.isdir(item_path) and 'bin' in os.listdir(item_path):
            extracted_folder = item_path
            break
    
    bin_path = os.path.join(extracted_folder, "bin") if extracted_folder else None
    print(f"解压完成, bin目录: {bin_path}")
    return bin_path

def add_to_env(bin_path):
    if not bin_path:
        return False
    
    try:
        setx_path = os.environ.get('PATH', '')
        if bin_path.lower() not in setx_path.lower():
            new_path = setx_path + ';' + bin_path
            subprocess.run(f'setx PATH "{new_path}"', shell=True, capture_output=True)
            print(f"已添加环境变量: {bin_path}")
        return True
    except Exception as e:
        print(f"添加环境变量失败: {e}")
        return False

def main():
    print("=" * 50)
    print("Windows ffmpeg 自动安装脚本")
    print("=" * 50)
    
    if check_ffmpeg():
        result = subprocess.run(["ffmpeg", "-version"], capture_output=True, text=True, shell=True)
        print(f"ffmpeg 已安装: {result.stdout.splitlines()[0]}")
    else:
        print("未检测到 ffmpeg，开始下载...")
        
        zip_path = download_ffmpeg()
        
        if os.path.exists(FFMPEG_DIR):
            shutil.rmtree(FFMPEG_DIR)
        
        bin_path = extract_ffmpeg(zip_path)
        
        if bin_path:
            add_to_env(bin_path)
    
    print("\n" + "=" * 50)
    print(f"安装目录: {FFMPEG_DIR}")
    print(f"bin目录: {bin_path if 'bin_path' in locals() else 'N/A'}")
    print("请重启终端使环境变量生效")
    print("=" * 50)

if __name__ == "__main__":
    main()