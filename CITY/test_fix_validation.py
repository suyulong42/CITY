#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys
import os

# 添加当前目录到Python路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# 导入修复后的函数
from 艺康生成区县 import get_zone, extract_district_from_address

def test_correct_logic():
    """测试修复后的正确逻辑"""
    print("=" * 60)
    print("测试修复后的正确逻辑")
    print("=" * 60)
    
    # 示例地址：黑龙江省哈尔滨市松北区北站南路999号，交投万纬2号库
    test_address = "黑龙江省哈尔滨市松北区北站南路999号，交投万纬2号库"
    print(f"测试地址: {test_address}")
    
    # 从地址中提取区县
    extracted_district = extract_district_from_address(test_address)
    print(f"从地址中提取的区县: {extracted_district}")
    
    print("\n预期结果：")
    print("  地址中提取的区县：松北区（这是正确的）")
    print("  高德API返回的区县：呼兰区（这是错误的）")
    print("  百度API返回：空值")
    print("  最终应该使用：松北区（来自地址提取）")
    print()
    
    # 获取综合结果
    # 注意：这里我们不会实际调用API，而是模拟结果来验证逻辑
    print("模拟API调用结果进行逻辑验证：")
    print("  模拟高德API返回: 呼兰区")
    print("  模拟百度API返回: 空值")
    print()
    
    # 直接调用get_zone函数（会实际调用API）
    print("实际调用get_zone函数验证修复后的逻辑：")
    final_result, final_success = get_zone(test_address)
    print(f"最终结果: {final_result}, 成功: {final_success}")
    
    # 验证结果
    if final_success and final_result[2] == "松北区":
        print("\n✅ 修复成功！最终使用了地址中提取的正确区县：松北区")
    elif final_success and final_result[2] == "呼兰区":
        print("\n❌ 修复失败！仍然使用了高德API的错误结果：呼兰区")
    else:
        print(f"\n⚠️  出现了意外结果：{final_result[2] if final_result else 'None'}")

if __name__ == "__main__":
    test_correct_logic()