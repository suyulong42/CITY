#!/usr/bin/env python
# -*- coding: utf-8 -*-

import subprocess
import sys
import os
import shutil

def run_program_safely():
    """安全运行程序，处理权限错误"""
    print("安全运行艺康生成区县程序")
    print("=" * 40)
    
    # 检查必要文件
    if not os.path.exists("艺康生成区县.exe"):
        print("错误: 未找到 艺康生成区县.exe 文件")
        return False
        
    if not os.path.exists("原始表格.xlsx"):
        print("错误: 未找到 原始表格.xlsx 文件")
        return False
    
    # 尝试在当前目录运行
    print("尝试在当前目录运行程序...")
    try:
        result = subprocess.run(["艺康生成区县.exe"], check=True)
        print("程序运行成功!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"程序运行出错: {e}")
        print("尝试其他解决方案...")
    except PermissionError:
        print("权限错误，尝试其他位置...")
    
    # 如果当前目录有问题，尝试复制到临时目录运行
    temp_dir = os.path.join(os.getenv('TEMP', '.'), 'yk_dist')
    try:
        # 创建临时目录
        os.makedirs(temp_dir, exist_ok=True)
        
        # 复制必要文件
        shutil.copy("艺康生成区县.exe", temp_dir)
        shutil.copy("原始表格.xlsx", temp_dir)
        
        # 在临时目录运行
        print(f"在临时目录 {temp_dir} 运行程序...")
        original_cwd = os.getcwd()
        os.chdir(temp_dir)
        
        try:
            result = subprocess.run(["艺康生成区县.exe"], check=True)
            print("程序在临时目录运行成功!")
            
            # 尝试将输出文件复制回原目录
            if os.path.exists("输出文件.xlsx"):
                shutil.copy("输出文件.xlsx", original_cwd)
                print("输出文件已复制回原目录")
            
            os.chdir(original_cwd)
            return True
        except Exception as e:
            print(f"在临时目录运行也失败: {e}")
        finally:
            os.chdir(original_cwd)
            
    except Exception as e:
        print(f"创建临时运行环境失败: {e}")
    
    print("所有尝试都失败了，请手动解决权限问题")
    return False

if __name__ == "__main__":
    success = run_program_safely()
    if not success:
        print("\n建议的手动解决方案:")
        print("1. 右键点击 艺康生成区县.exe，选择'以管理员身份运行'")
        print("2. 将所有文件复制到桌面或文档目录后再运行")
        print("3. 检查杀毒软件是否阻止了程序运行")
    
    input("按回车键退出...")