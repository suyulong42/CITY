#!/usr/bin/env python
# -*- coding: utf-8 -*-

# 测试改进后的主程序

import sys
import os

# 添加当前目录到Python路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# 从主程序中导入需要的函数
from 艺康生成区县 import get_gaode_zone, get_baidu_zone, extract_district_from_address

def test_address_processing():
    """测试地址处理功能"""
    print("测试改进后的地址处理功能")
    print("="*50)
    
    # 测试地址
    test_addresses = [
        "甘肃省兰州市中川机场233号甘肃东航航食",
        "安徽省合肥市肥西县小庙镇皇嘉路小庙工业园区",
        "河南省郑州市惠济区花溪路枫华物流园内忠望仓储中心"
    ]
    
    for address in test_addresses:
        print(f"\n测试地址: {address}")
        print("-"*50)
        
        # 从地址中提取区县
        extracted = extract_district_from_address(address)
        print(f"从地址中提取的区县: {extracted}")
        
        # 测试高德地图API
        print("\n高德地图API查询:")
        gaode_result, gaode_success = get_gaode_zone(address, None)
        if gaode_success:
            print(f"  结果: 省={gaode_result[0]}, 市={gaode_result[1]}, 区县={gaode_result[2]}")
        else:
            print("  查询失败")
        
        # 测试百度地图API
        print("\n百度地图API查询:")
        baidu_result, baidu_success = get_baidu_zone(address, None)
        if baidu_success:
            print(f"  结果: 省={baidu_result[0]}, 市={baidu_result[1]}, 区县={baidu_result[2]}")
        else:
            print("  查询失败")
        
        print("="*50)

if __name__ == "__main__":
    test_address_processing()