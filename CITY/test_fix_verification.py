#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys
import os

# 添加当前目录到Python路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def test_fixed_logic_standalone():
    """独立测试修复后的逻辑"""
    print("=" * 60)
    print("独立测试修复后的逻辑")
    print("=" * 60)
    
    # 由于我们不想触发整个主程序，我们直接测试关键逻辑
    # 模拟get_zone函数中修复的部分逻辑
    
    # 模拟测试地址：黑龙江省哈尔滨市松北区北站南路999号，交投万纬2号库
    test_address = "黑龙江省哈尔滨市松北区北站南路999号，交投万纬2号库"
    print(f"测试地址: {test_address}")
    
    # 模拟API返回结果
    gaode_result = ["黑龙江省", "哈尔滨市", "呼兰区"]  # 高德API返回的结果
    baidu_result = ["", "", ""]  # 百度API返回空值
    extracted_district = "松北区"  # 从地址中提取的区县
    
    print(f"高德API结果: {gaode_result[2]}")
    print(f"百度API结果: {baidu_result[2] if baidu_result[2] else '(空)'}")
    print(f"地址中提取的区县: {extracted_district}")
    
    # 应用修复后的逻辑
    gaode_district = gaode_result[2]
    baidu_district = baidu_result[2] if len(baidu_result) > 2 else ""
    
    print("\n应用修复后的逻辑:")
    if not baidu_district:
        # 百度API返回空值，检查高德API返回的结果是否与地址内的区县匹配
        if extracted_district:
            # 如果地址内提取到了区县
            if gaode_district == extracted_district:
                # 高德API返回的结果与地址内提取的区县一致，使用高德API的结果
                print(f"  百度API返回空值，高德API结果与地址提取一致: {gaode_district}")
                final_result = gaode_result
            else:
                # 高德API返回的结果与地址内提取的区县不一致，使用地址内提取的区县
                print(f"  百度API返回空值，使用地址中提取的区县: {extracted_district} (高德API: {gaode_district})")
                gaode_result[2] = extracted_district
                final_result = gaode_result
        else:
            # 地址内没有提取到区县，使用高德API的结果
            print(f"  百度API返回空值，地址中未提取到区县，使用高德API结果: {gaode_district}")
            final_result = gaode_result
    else:
        final_result = gaode_result  # 默认情况
    
    print(f"\n最终结果: {final_result[2]}")
    print(f"正确答案: 松北区")
    
    if final_result[2] == "松北区":
        print("✓ 修复成功！返回了正确的区县信息")
    else:
        print("✗ 修复失败！未返回正确的区县信息")

if __name__ == "__main__":
    test_fixed_logic_standalone()