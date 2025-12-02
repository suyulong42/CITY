#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
打包脚本 - 用于生成艺康生成区县.exe可执行文件
"""

import os
import sys
import subprocess

def build_executable():
    """使用PyInstaller打包生成exe文件"""
    print("开始打包生成艺康生成区县.exe...")
    
    # 获取当前目录
    current_dir = os.path.dirname(os.path.abspath(__file__))
    print(f"当前目录: {current_dir}")
    
    # 切换到项目目录
    os.chdir(current_dir)
    
    # PyInstaller命令
    # --onefile: 生成单个exe文件
    # --add-data: 添加数据文件（原始表格.xlsx）
    # --name: 指定生成的exe文件名
    # --icon: 可以指定图标文件（如果有）
    cmd = [
        sys.executable, "-m", "PyInstaller",
        "--onefile",
        "--name", "艺康生成区县",
        "--add-data", "原始表格.xlsx;.",
        "艺康生成区县.py"
    ]
    
    print("执行命令:", " ".join(cmd))
    
    try:
        # 执行打包命令
        result = subprocess.run(cmd, check=True, capture_output=True, text=True)
        print("打包成功完成！")
        print("stdout:", result.stdout)
        return True
    except subprocess.CalledProcessError as e:
        print("打包失败！")
        print("stderr:", e.stderr)
        print("stdout:", e.stdout)
        return False
    except FileNotFoundError:
        print("错误：找不到PyInstaller，请先安装PyInstaller")
        print("安装命令：pip install pyinstaller")
        return False

def check_requirements():
    """检查必要的依赖"""
    print("检查依赖...")
    
    try:
        import PyInstaller
        print("✓ PyInstaller已安装")
    except ImportError:
        print("✗ PyInstaller未安装")
        print("请先安装PyInstaller：pip install pyinstaller")
        return False
    
    # 检查必要的文件是否存在
    required_files = ["艺康生成区县.py", "原始表格.xlsx"]
    for file in required_files:
        if not os.path.exists(file):
            print(f"✗ 缺少必要文件: {file}")
            return False
        print(f"✓ 找到文件: {file}")
    
    return True

def main():
    """主函数"""
    print("="*50)
    print("艺康生成区县.exe 打包工具")
    print("="*50)
    
    # 检查依赖
    if not check_requirements():
        print("依赖检查失败，请检查上述错误。")
        return
    
    # 执行打包
    if build_executable():
        # 显示生成的exe文件位置
        dist_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "dist")
        exe_path = os.path.join(dist_dir, "艺康生成区县.exe")
        
        if os.path.exists(exe_path):
            print(f"\n✓ 打包成功！")
            print(f"生成的exe文件位置: {exe_path}")
            print(f"文件大小: {os.path.getsize(exe_path) / 1024 / 1024:.1f} MB")
        else:
            print("✗ 未找到生成的exe文件")
    else:
        print("✗ 打包失败")

if __name__ == "__main__":
    main()