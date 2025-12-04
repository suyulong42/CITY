#!/usr/bin/env python
# -*- coding: utf-8 -*-

import sys
import os

# 添加当前目录到Python路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# 从主程序中导入关键函数进行测试
from 艺康生成区县 import extract_district_from_address

def test_conflict_address():
    """测试冲突地址的处理"""
    # 冲突地址：包含金华市但又有莲都区（丽水市的区县）
    conflict_address = "浙江省金华市丽水市莲都区南明山街道惠民街963号交普丽水物流园"
    
    print("测试冲突地址处理:")
    print("="*50)
    print(f"测试地址: {conflict_address}")
    
    # 从地址中提取区县
    extracted_district = extract_district_from_address(conflict_address)
    print(f"从地址中提取的区县: {extracted_district}")
    
    # 验证提取结果
    if extracted_district == "莲都区":
        print("✓ 正确提取了莲都区")
        print("  说明：代码能够正确识别地址中的具体区县信息")
    else:
        print(f"✗ 期望提取'莲都区'，但实际提取了'{extracted_district}'")
    
    print("\n" + "="*50)
    print("测试正常地址:")
    
    # 正常地址测试
    normal_address = "浙江省丽水市莲都区南明山街道惠民街963号交普丽水物流园"
    normal_extracted = extract_district_from_address(normal_address)
    print(f"正常地址: {normal_address}")
    print(f"提取结果: {normal_extracted}")
    
    if normal_extracted == "莲都区":
        print("✓ 正常地址处理正确")
    else:
        print(f"✗ 正常地址处理错误，期望'莲都区'，实际'{normal_extracted}'")

if __name__ == "__main__":
    test_conflict_address()