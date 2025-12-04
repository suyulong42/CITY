#!/usr/bin/env python
# -*- coding: utf-8 -*-

import sys
import os

# 添加当前目录到Python路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# 导入区县提取函数
from 艺康生成区县 import extract_district_from_address

def test_address_parsing():
    # 您提供的测试地址
    test_address = "浙江省丽水市丽水市莲都区南明山街道惠民街963号交普丽水物流园"
    
    print(f"测试地址: {test_address}")
    print("="*50)
    
    # 使用代码中的函数提取区县
    extracted_district = extract_district_from_address(test_address)
    
    print(f"从地址中提取的区县: {extracted_district}")
    
    # 分析地址组成部分
    print("\n地址分析:")
    print("- 省份: 浙江省")
    print("- 地级市: 丽水市")
    print("- 区县: 莲都区")
    print("- 街道: 南明山街道")
    print("- 详细地址: 惠民街963号交普丽水物流园")
    
    # 检查为什么可能没有提取到正确的区县
    if extracted_district != "莲都区":
        print(f"\n注意: 提取结果 '{extracted_district}' 与预期的 '莲都区' 不一致")
        print("可能的原因:")
        print("1. 地址中包含'丽水市'重复出现，可能导致正则表达式匹配出现问题")
        print("2. '莲都区'后面紧跟着'南明山街道'，可能影响了匹配")
        print("3. 代码中的非标准区域关键词过滤可能排除了正确结果")

if __name__ == "__main__":
    test_address_parsing()