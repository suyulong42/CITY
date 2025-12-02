#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys
import os

# 添加当前目录到Python路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# 导入相关函数
from 艺康生成区县 import get_zone

def test_fixed_logic():
    """测试修复后的逻辑"""
    print("=" * 60)
    print("测试修复后的逻辑")
    print("=" * 60)
    
    # 示例地址：黑龙江省哈尔滨市松北区北站南路999号，交投万纬2号库
    test_address = "黑龙江省哈尔滨市松北区北站南路999号，交投万纬2号库"
    print(f"测试地址: {test_address}")
    
    # 获取综合结果（使用修复后的逻辑）
    final_result, final_success = get_zone(test_address)
    print(f"修复后的结果: {final_result}, 成功: {final_success}")
    
    print("\n分析：")
    print(f"  修复后返回的区县: {final_result[2] if final_result and len(final_result) > 2 else 'None'}")
    print(f"  正确的区县应该是: 松北区")
    
    if final_result and len(final_result) > 2 and final_result[2] == "松北区":
        print("  ✓ 修复成功！返回了正确的区县信息")
    else:
        print("  ✗ 修复失败！未返回正确的区县信息")

if __name__ == "__main__":
    test_fixed_logic()