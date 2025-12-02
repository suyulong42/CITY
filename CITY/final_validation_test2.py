#!/usr/bin/env python
# -*- coding: utf-8 -*-

# 最终验证测试脚本 - 验证所有修复

import sys
import os

# 添加当前目录到Python路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# 从主程序中导入需要的函数
from 艺康生成区县 import extract_district_from_address

# 测试用例
test_cases = [
    # 中川机场案例
    ("甘肃省兰州市中川机场233号甘肃东航航食", "皋兰县"),
    
    # 江阴市案例
    ("江苏省无锡市江阴市忠义街店6-116、6-117、6-208無夕小笼店", "江阴市"),
    
    # 其他已知正确案例
    ("安徽省合肥市肥西县小庙镇皇嘉路小庙工业园区", "肥西县"),
    ("河南省郑州市惠济区花溪路枫华物流园内忠望仓储中心", "惠济区"),
    
    # 滨湖区案例（确保不会误判）
    ("江苏省无锡市滨湖区某某街道", "滨湖区")
]

print("最终验证测试 - 所有修复")
print("="*60)

all_correct = True

for address, expected in test_cases:
    print(f"\n测试地址: {address}")
    print(f"期望结果: {expected}")
    
    result = extract_district_from_address(address)
    print(f"实际结果: {result}")
    
    if result == expected:
        print("✓ 通过")
    else:
        print("✗ 失败")
        all_correct = False

print("\n" + "="*60)
if all_correct:
    print("✓ 所有测试通过！")
else:
    print("✗ 部分测试失败，请检查代码。")
print("测试完成")