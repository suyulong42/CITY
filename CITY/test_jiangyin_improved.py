#!/usr/bin/env python
# -*- coding: utf-8 -*-

# 测试改进后的江阴市识别功能

import sys
import os

# 添加当前目录到Python路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# 从主程序中导入需要的函数
from 艺康生成区县 import extract_district_from_address

# 测试地址
test_addresses = [
    "江苏省无锡市江阴市忠义街店6-116、6-117、6-208無夕小笼店",
    "江苏省无锡市江阴市",
    "江阴市某某街道",
    "江苏省江阴市某某镇",
    "无锡市江阴市某某路"
]

print("测试改进后的江阴市识别功能")
print("="*60)

for address in test_addresses:
    print(f"\n地址: {address}")
    result = extract_district_from_address(address)
    print(f"提取结果: {result}")

print("\n" + "="*60)
print("测试完成")