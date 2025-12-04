#!/usr/bin/env python
# -*- coding: utf-8 -*-

import re

def extract_district_from_address(address):
    """从地址中提取标准区县信息"""
    # 标准的区县后缀 
    district_suffixes = ['县', '区', '旗', '自治县', '自治旗', '县级市']
    
    # 尝试从地址中直接提取标准区县名称
    for suffix in district_suffixes:
        # 查找形如"xx县"、"xx区"等标准模式
        # 修正正则表达式，避免排除正确的区县名称
        pattern = r'([^省市自治区盟]+)' + suffix
        matches = re.findall(pattern, address)
        if matches:
            # 检查匹配的名称是否合理（避免匹配到"商务区"等非标准名称）
            for match in matches:
                district_name = match + suffix
                # 只有当名称长度合理且不包含明显的非区县词汇时才返回
                if 2 <= len(match) <= 10:
                    # 检查是否包含非标准区域词汇
                    non_standard_keywords = ['商务区', '开发区', '街道', '社区', '大道', '路', '工业区', '镇', '示范区', '保税区', '试验区', '港区', '集聚区', '车库', '城乡一体化', '投资区', '物流园', '园区']
                    if not any(keyword in district_name for keyword in non_standard_keywords):
                        return district_name
    
    return None

# 分析冲突地址
conflict_address = "浙江省金华市丽水市莲都区南明山街道惠民街963号交普丽水物流园"

print(f"冲突地址: {conflict_address}")
print("="*60)

# 1. 提取区县
extracted_district = extract_district_from_address(conflict_address)
print(f"从地址中提取的区县: {extracted_district}")

# 2. 分析地址结构
print("\n地址结构分析:")
parts = conflict_address.split('市')
print("按'市'分割的部分:")
for i, part in enumerate(parts):
    print(f"  [{i}] {part}")

# 3. 检查是否包含多个城市信息
cities_in_address = []
if "金华市" in conflict_address:
    cities_in_address.append("金华市")
if "丽水市" in conflict_address:
    cities_in_address.append("丽水市")
    
print(f"\n地址中包含的城市: {cities_in_address}")

# 4. 地理关系说明
print("\n地理关系说明:")
print("  金华市和丽水市都是浙江省的地级市")
print("  义乌市是金华市下辖的县级市")
print("  莲都区是丽水市的市辖区")
print("\n地址矛盾点:")
print("  地址开头是'浙江省金华市'，但又包含了'丽水市莲都区'")
print("  这是一个自相矛盾的地址")

# 5. 正确的处理方式
print("\n正确的处理方式应该是:")
print("  1. 识别地址中的矛盾信息")
print("  2. 优先使用更具体的信息，即'莲都区'")
print("  3. 因为'莲都区'是明确的区县名称，而API可能因为'金华市'返回了'义乌市'")
print(f"  4. 应该返回: 莲都区 (而不是 {extracted_district})")

# 6. 检查现有代码逻辑
print("\n现有代码逻辑检查:")
print("  根据您提供的日志，代码提取到了'莲都区'，但最终结果却是'义乌市'")
print("  这表明代码中可能存在逻辑缺陷，没有正确处理这种地址冲突情况")