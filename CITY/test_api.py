#!/usr/bin/env python
# -*- coding: utf-8 -*-

import requests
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

def get_gaode_zone(location):
    """使用高德地图API获取地理编码信息"""
    print(f"正在查询高德地图API: {location}")
    url = 'https://restapi.amap.com/v3/geocode/geo?'
    key = '12edb93cd8a282b19bdc3525ad3d1a8a'  # 请确认Key有效
    link = f'{url}address={location}&key={key}'

    try:
        response = requests.get(link, timeout=10)
        response.raise_for_status()  # 检查HTTP状态

        results = response.json()
        if results.get('status') == '1' and results.get('geocodes'):
            province = str(results['geocodes'][0].get('province', ''))
            city = str(results['geocodes'][0].get('city', ''))
            district = str(results['geocodes'][0].get('district', ''))
            
            print(f"  高德API返回结果: 省={province}, 市={city}, 区县={district}")
            return (province, city, district), True
        else:
            error_msg = results.get('info', f"API error: {results.get('status')}")
            print(f"  高德API错误: {error_msg}")
            return ("", "", ""), False
    except Exception as e:
        print(f"  高德API请求异常: {str(e)}")
        return ("", "", ""), False

def get_baidu_zone(location):
    """使用百度地图API获取地理编码信息"""
    print(f"正在查询百度地图API: {location}")
    url = 'http://api.map.baidu.com/geocoding/v3/'
    key = '9PecI1yfcLwVrc6HNDkpdinM'  # 百度地图API Key
    params = {
        'address': location,
        'output': 'json',
        'ak': key
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()

        results = response.json()
        if results.get('status') == 0 and results.get('result'):
            # 百度地图返回的结果结构与高德不同
            result = results['result']
            address_components = result.get('addressComponent', {})
            
            province = str(address_components.get('province', ''))
            city = str(address_components.get('city', ''))
            district = str(address_components.get('district', ''))
            
            print(f"  百度API返回结果: 省={province}, 市={city}, 区县={district}")
            
            # 百度地图的区县信息可能为空，需要处理
            if district and district not in ['[]', '']:
                return (province, city, district), True
            else:
                # 如果没有区县信息，尝试使用城市信息
                return (province, city, city), True
        else:
            error_msg = results.get('msg', f"API error: {results.get('status')}")
            print(f"  百度API错误: {error_msg}")
            return ("", "", ""), False
    except Exception as e:
        print(f"  百度API请求异常: {str(e)}")
        return ("", "", ""), False

# 测试地址
test_address = "甘肃省兰州市中川机场233号甘肃东航航食"

print("测试地址:", test_address)
print("")

# 首先尝试从地址中提取区县
extracted_district = extract_district_from_address(test_address)
print("从地址中提取的区县:", extracted_district)
print("")

# 使用高德地图API查询
gaode_result, gaode_success = get_gaode_zone(test_address)

# 使用百度地图API查询
baidu_result, baidu_success = get_baidu_zone(test_address)

print("\n综合判断:")
if gaode_success and baidu_success:
    gaode_district = gaode_result[2] if len(gaode_result) > 2 else ""
    baidu_district = baidu_result[2] if len(baidu_result) > 2 else ""
    
    if gaode_district == baidu_district and gaode_district:
        print(f"两个API结果一致，最终区县: {gaode_district}")
    elif gaode_district:
        print(f"优先使用高德API结果: {gaode_district}")
    elif baidu_district:
        print(f"使用百度API结果: {baidu_district}")
    else:
        print("两个API都未返回有效区县信息")
elif gaode_success:
    gaode_district = gaode_result[2] if len(gaode_result) > 2 else ""
    if gaode_district:
        print(f"仅高德API成功，最终区县: {gaode_district}")
    else:
        print("高德API未返回有效区县信息")
elif baidu_success:
    baidu_district = baidu_result[2] if len(baidu_result) > 2 else ""
    if baidu_district:
        print(f"仅百度API成功，最终区县: {baidu_district}")
    else:
        print("百度API未返回有效区县信息")
else:
    print("两个API都查询失败")