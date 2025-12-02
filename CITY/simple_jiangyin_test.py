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
    
    # 特殊处理常见的县级市
    county_level_cities = ['九寨沟', '晋江', '江阴']
    for city in county_level_cities:
        if city in address:
            # 检查是否后面紧跟着其他词汇，避免匹配到更大的市
            pos = address.find(city)
            if pos + len(city) < len(address):
                next_chars = address[pos + len(city):pos + len(city) + 3]
                if not next_chars.startswith('市'):
                    result = city + "市"
                    return result
            else:
                # 如果在地址末尾，直接返回
                result = city + "市"
                return result
    
    # 特殊处理余姚（独立处理以保持向后兼容）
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
result = extract_district_from_address(test_address)
print("提取结果:", result)

# 验证结果是否正确
if result == "江阴市":
    print("✓ 正确识别江阴市")
else:
    print("✗ 未能正确识别江阴市")