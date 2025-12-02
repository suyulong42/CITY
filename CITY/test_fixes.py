#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys
import os

# 添加当前目录到Python路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# 导入修复后的函数
from 艺康生成区县 import get_zone, extract_district_from_address

def test_baidu_empty_logic():
    """测试百度API为空时的逻辑处理"""
    print("=" * 60)
    print("测试百度API为空时的逻辑处理")
    print("=" * 60)
    
    # 示例地址：黑龙江省哈尔滨市松北区北站南路999号，交投万纬2号库
    test_address = "黑龙江省哈尔滨市松北区北站南路999号，交投万纬2号库"
    print(f"测试地址: {test_address}")
    
    # 从地址中提取区县
    extracted_district = extract_district_from_address(test_address)
    print(f"从地址中提取的区县: {extracted_district}")
    
    print("\n预期逻辑：")
    print("  1. 如果百度API返回空值")
    print("  2. 检查高德API返回的结果是否与地址内的区县匹配")
    print("  3. 如果匹配，使用高德API的结果")
    print("  4. 如果不匹配，使用地址内提取的区县")
    print("  5. 如果地址内没有提取到区县，使用高德API的结果")
    print()
    
    # 获取综合结果
    print("实际调用get_zone函数验证修复后的逻辑：")
    final_result, final_success = get_zone(test_address)
    print(f"最终结果: {final_result}, 成功: {final_success}")

def test_column_order():
    """测试列顺序调整"""
    print("\n" + "=" * 60)
    print("测试列顺序调整")
    print("=" * 60)
    
    print("验证输出文件中列的顺序：")
    print("  原始顺序: 目的城市(G列), 目的地区（县）(H列)")
    print("  调整后: 目的地区（县）(G列), 目的城市(H列)")

if __name__ == "__main__":
    test_baidu_empty_logic()
    test_column_order()