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
    
    # 如果没有找到标准区县名称，尝试匹配常见的县级市
    # 特别处理一些常见的县级市，如余姚、九寨沟等
    county_level_cities = ['九寨沟', '晋江']
    for city in county_level_cities:
        if city in address:
            return city + "市"  # 晋江是县级市
    
    # 特殊处理余姚（余姚市是县级市）
    if '余姚' in address and '余姚市' not in address:
        # 检查是否后面紧跟着其他词汇，避免匹配到"余姚市"
        if address.find('余姚') + 2 < len(address):
            next_chars = address[address.find('余姚') + 2:address.find('余姚') + 5]
            if not next_chars.startswith('市'):
                return "余姚市"
    
    return None

# 测试地址
test_address = "河南省郑州市惠济区花溪路枫华物流园内忠望仓储中心"

print("测试地址:", test_address)
print("")

# 使用extract_district_from_address函数提取区县
extracted_district = extract_district_from_address(test_address)
print("从地址中提取的区县:", extracted_district)

# 模拟get_zone函数中的处理逻辑
print("\n模拟get_zone函数处理过程:")

# 首先检查地址中是否包含标准的区县名称
print("1. 检查地址中是否包含标准的区县名称...")
for suffix in ['县', '区', '旗', '自治县', '自治旗', '县级市']:
    pattern = r'([^省市自治区盟]+)' + suffix
    matches = re.findall(pattern, test_address)
    if matches:
        print(f"   找到匹配的{suffix}模式:", matches)
        for match in matches:
            district_name = match + suffix
            print(f"   匹配项完整名称: {district_name}")
            
            # 检查是否为非标准区域
            non_standard_keywords = ['商务区', '开发区', '街道', '社区', '大道', '路', '工业区', '镇', '示范区', '保税区', '试验区', '港区', '集聚区', '车库', '城乡一体化', '投资区', '物流园', '园区']
            is_non_standard = any(keyword in district_name for keyword in non_standard_keywords)
            print(f"   是否为非标准区域: {is_non_standard}")
            
            if not is_non_standard:
                print(f"   最终提取的区县: {district_name}")
                break
        break
else:
    print("   未找到标准的区县名称")