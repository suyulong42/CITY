#!/usr/bin/env python
# -*- coding: utf-8 -*-

import sys
import os
import re

# 添加当前目录到Python路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# 从主程序中复制关键函数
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
    
    # 特殊处理常见的县级市（包括单独出现的市名）
    county_level_cities = ['九寨沟', '晋江', '江阴']
    for city in county_level_cities:
        # 查找完整的"xx市"模式
        if city + "市" in address:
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

# 模拟完整处理流程
def debug_full_process(test_address):
    print(f"测试地址: {test_address}")
    print("="*60)
    
    # 1. 首先测试直接从地址中提取区县
    extracted_district = extract_district_from_address(test_address)
    print(f"1. 从地址中直接提取的区县: {extracted_district}")
    
    # 2. 检查是否包含特殊关键词（可能导致返回义乌市）
    special_keywords = {
        "中川机场": "皋兰县",
        "兰州新区": "皋兰县"
    }
    
    print("\n2. 检查特殊关键词:")
    for keyword, target_district in special_keywords.items():
        if keyword in test_address:
            print(f"   发现特殊关键词: {keyword} -> 应该返回: {target_district}")
        else:
            print(f"   未发现特殊关键词: {keyword}")
    
    # 3. 检查是否包含县级市关键词
    county_cities = ['义乌', '江阴', '余姚', '九寨沟', '晋江']
    print("\n3. 检查县级市关键词:")
    for city in county_cities:
        if city in test_address:
            print(f"   发现可能的县级市: {city}")
            if city + "市" in test_address:
                print(f"   发现完整模式: {city}市")
        else:
            print(f"   未发现: {city}")
    
    # 4. 详细分析地址结构
    print("\n4. 详细地址分析:")
    print(f"   是否包含'莲都区': {'莲都区' in test_address}")
    print(f"   是否包含'义乌': {'义乌' in test_address}")
    print(f"   是否包含'物流园': {'物流园' in test_address}")
    
    # 5. 检查正则表达式匹配
    print("\n5. 正则表达式匹配测试:")
    district_suffixes = ['县', '区', '旗', '自治县', '自治旗', '县级市']
    for suffix in district_suffixes:
        pattern = r'([^省市自治区盟]+)' + suffix
        matches = re.findall(pattern, test_address)
        print(f"   '{suffix}'后缀匹配: {matches}")
    
    # 6. 检查非标准关键词过滤
    print("\n6. 非标准关键词检查:")
    non_standard_keywords = ['商务区', '开发区', '街道', '社区', '大道', '路', '工业区', '镇', '示范区', '保税区', '试验区', '港区', '集聚区', '车库', '城乡一体化', '投资区', '物流园', '园区']
    
    # 检查"莲都区"是否会被过滤
    if "莲都区" in test_address:
        is_filtered = any(keyword in "莲都区" for keyword in non_standard_keywords)
        print(f"   '莲都区'是否被非标准关键词过滤: {is_filtered}")
        if is_filtered:
            for keyword in non_standard_keywords:
                if keyword in "莲都区":
                    print(f"     被'{keyword}'过滤")

# 测试您提供的地址
test_address = "浙江省丽水市丽水市莲都区南明山街道惠民街963号交普丽水物流园"
debug_full_process(test_address)

print("\n" + "="*60)
print("如果以上分析没有显示出返回'义乌市'的原因，那么可能：")
print("1. 数据源中存在其他包含'义乌'的地址，处理时发生了混淆")
print("2. Excel表格中某一行的数据被错误处理")
print("3. 存在其他我们尚未发现的特殊处理逻辑")