#!/usr/bin/env python
# -*- coding: utf-8 -*-

import PyInstaller.__main__
import os

# 获取当前目录
current_dir = os.path.dirname(os.path.abspath(__file__))
print(f"当前目录: {current_dir}")

# 设置参数
args = [
    '艺康生成区县.py',
    '--onefile',
    '--name', '艺康生成区县',
    '--add-data', '原始表格.xlsx;.',
    '--distpath', current_dir,
    '--workpath', os.path.join(current_dir, 'build'),
    '--specpath', current_dir
]

print("开始打包...")
print(f"参数: {args}")

try:
    PyInstaller.__main__.run(args)
    print("打包完成!")
    
    # 检查生成的exe文件
    exe_path = os.path.join(current_dir, '艺康生成区县.exe')
    if os.path.exists(exe_path):
        size = os.path.getsize(exe_path)
        print(f"生成的exe文件: {exe_path}")
        print(f"文件大小: {size / 1024 / 1024:.2f} MB")
    else:
        print("未找到生成的exe文件")
        
except Exception as e:
    print(f"打包过程中出现错误: {e}")