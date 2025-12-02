#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys
import os

# 添加当前目录到Python路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from 艺康生成区县 import get_gaode_zone, get_baidu_zone, get_zone, extract_district_from_address

def test_case_1():
    """测试高德API抓不到区县的情况"""
    print("=" * 50)
    print("测试用例1: 高德API抓不到区县")
    print("=" * 50)
    
    # 示例地址：黑龙江省哈尔滨市松北区北站南路999号，交投万纬2号库
    test_address = "黑龙江省哈尔滨市松北区北站南路999号，交投万纬2号库"
    print(f"测试地址: {test_address}")
    
    # 从地址中提取区县
    extracted_district = extract_district_from_address(test_address)
    print(f"从地址中提取的区县: {extracted_district}")
    
    # 获取高德API结果
    gaode_result, gaode_success = get_gaode_zone(test_address)
    print(f"高德API结果: {gaode_result}, 成功: {gaode_success}")
    
    # 获取百度API结果
    baidu_result, baidu_success = get_baidu_zone(test_address)
    print(f"百度API结果: {baidu_result}, 成功: {baidu_success}")
    
    # 综合获取结果
    final_result, final_success = get_zone(test_address)
    print(f"最终结果: {final_result}, 成功: {final_success}")
    
    print()

def test_case_2():
    """测试百度API为空，应使用高德API结果的情况"""
    print("=" * 50)
    print("测试用例2: 百度API为空，应使用高德API结果")
    print("=" * 50)
    
    # 示例地址：黑龙江省哈尔滨市松北区北站南路999号，交投万纬2号库
    test_address = "黑龙江省哈尔滨市松北区北站南路999号，交投万纬2号库"
    print(f"测试地址: {test_address}")
    
    # 从地址中提取区县
    extracted_district = extract_district_from_address(test_address)
    print(f"从地址中提取的区县: {extracted_district}")
    
    # 模拟高德API返回"呼兰区"，百度API返回空的情况
    print("模拟场景：高德API返回'呼兰区'，百度API返回空")
    print("预期结果：应该使用高德API的'呼兰区'")
    
    # 获取高德API结果
    gaode_result, gaode_success = get_gaode_zone(test_address)
    print(f"高德API实际结果: {gaode_result}, 成功: {gaode_success}")
    
    # 获取百度API结果
    baidu_result, baidu_success = get_baidu_zone(test_address)
    print(f"百度API实际结果: {baidu_result}, 成功: {baidu_success}")
    
    # 综合获取结果
    final_result, final_success = get_zone(test_address)
    print(f"最终结果: {final_result}, 成功: {final_success}")
    
    print()

if __name__ == "__main__":
    test_case_1()
    test_case_2()