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
test_address = "江苏省无锡市江阴市忠义街店6-116、6-117、6-208無夕小笼店"

print("测试地址:", test_address)
print("")

# 使用extract_district_from_address函数提取区县
extracted_district = extract_district_from_address(test_address)
print("从地址中提取的区县:", extracted_district)

# 分析地址中的所有可能区县名称
print("\n详细分析:")
district_suffixes = ['县', '区', '旗', '自治县', '自治旗', '县级市']
matches = []

for suffix in district_suffixes:
    pattern = r'([^省市自治区盟]+)' + suffix
    match = re.findall(pattern, test_address)
    if match:
        print(f"找到{suffix}模式:", match)
        matches.extend([(m + suffix, suffix) for m in match])

print("\n详细检查每个匹配项:")
for district_name, suffix in matches:
    print(f"  检查: {district_name}")
    non_standard_keywords = ['商务区', '开发区', '街道', '社区', '大道', '路', '工业区', '镇', '示范区', '保税区', '试验区', '港区', '集聚区', '车库', '城乡一体化', '投资区', '物流园', '园区']
    is_non_standard = any(keyword in district_name for keyword in non_standard_keywords)
    print(f"    是否为非标准区域: {is_non_standard}")
    if not is_non_standard:
        print(f"    *** 最终提取的区县: {district_name} ***")