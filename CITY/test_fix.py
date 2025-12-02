#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys
import os

# 添加当前目录到Python路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# 导入修复后的函数
from 艺康生成区县 import get_gaode_zone, get_baidu_zone, get_zone, extract_district_from_address

def test_case_1():
    """测试问题1：为什么高德API也抓不到区"""
    print("=" * 60)
    print("测试问题1：为什么高德API也抓不到区")
    print("=" * 60)
    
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
    
    print()

def test_case_2():
    """测试问题2：百度API为空时应该使用高德API结果"""
    print("=" * 60)
    print("测试问题2：百度API为空时应该使用高德API结果")
    print("=" * 60)
    
    # 示例地址：黑龙江省哈尔滨市松北区北站南路999号，交投万纬2号库
    test_address = "黑龙江省哈尔滨市松北区北站南路999号，交投万纬2号库"
    print(f"测试地址: {test_address}")
    
    # 从地址中提取区县
    extracted_district = extract_district_from_address(test_address)
    print(f"从地址中提取的区县: {extracted_district}")
    
    print("根据用户描述：")
    print("  高德API应该返回: 呼兰区")
    print("  百度API应该返回: 空")
    print("  正确结果应该是: 使用高德API的呼兰区")
    print()
    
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

def test_case_3():
    """测试问题2的另一个例子：百度抓到的地址是空的那么应该看看看看 高德api抓到的是否和地址内的能匹配到区县"""
    print("=" * 60)
    print("测试问题2的另一个例子：百度为空时使用高德API结果")
    print("=" * 60)
    
    # 示例地址：黑龙江省哈尔滨市松北区北站南路999号，交投万纬2号库
    test_address = "黑龙江省哈尔滨市松北区北站南路999号，交投万纬2号库"
    print(f"测试地址: {test_address}")
    
    print("根据用户描述：")
    print("  地址内包含: 松北区")
    print("  高德API返回: 呼兰区")
    print("  百度API返回: 空")
    print("  正确结果应该是: 使用高德API的呼兰区（因为百度为空，直接使用高德结果）")
    print()
    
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
    test_case_3()