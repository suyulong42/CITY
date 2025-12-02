#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys
import os

# 添加当前目录到Python路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# 导入相关函数
from 艺康生成区县 import get_zone, extract_district_from_address, get_gaode_zone, get_baidu_zone

def test_specific_address():
    """测试特定地址的处理逻辑"""
    print("=" * 60)
    print("测试特定地址的处理逻辑")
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
    
    # 获取综合结果
    final_result, final_success = get_zone(test_address)
    print(f"最终结果: {final_result}, 成功: {final_success}")
    
    print("\n分析：")
    print("  高德API返回: 呼兰区")
    print("  百度API返回: 空")
    print("  地址中提取: 松北区")
    print("  实际正确区县: 松北区")
    
    print("\n当前逻辑问题：")
    print("  当百度API返回空值时，系统直接使用高德API的结果（呼兰区）")
    print("  但地址中提取的区县（松北区）才是正确的")
    
    print("\n建议的解决方案：")
    print("  当百度API返回空值且高德API返回有效值时，")
    print("  如果地址中提取到了区县信息，应该优先使用地址中提取的区县")

if __name__ == "__main__":
    test_specific_address()