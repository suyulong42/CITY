#!/usr/bin/env python3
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

def get_baidu_zone(location):
    """使用百度地图API获取地理编码信息"""
    print(f"Querying Baidu API for location: {location}")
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
            
            # 百度地图的区县信息可能为空，需要处理
            if district and district not in ['[]', '']:
                print(f"  Baidu API returned district: {district}")
                return (province, city, district), True
            else:
                # 如果没有区县信息，尝试使用城市信息
                print(f"  Baidu API returned city info: {city}")
                return (province, city, city), True
        else:
            error_msg = results.get('msg', f"API error: {results.get('status')}")
            print(f"  Baidu API error: {error_msg}")
            return ("", "", ""), False
    except Exception as e:
        print(f"  Baidu API request exception: {str(e)}")
        return ("", "", ""), False

def get_gaode_zone(location):
    """使用高德地图API获取地理编码信息（原get_zone函数的逻辑）"""
    print(f"Querying Gaode API for location: {location}")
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
            
            # 尝试从原始地址中提取标准区县信息
            extracted_district = extract_district_from_address(location)
            
            # 新的逻辑：无论是否从地址中提取到区县，都要以API结果为准，但需要验证合理性
            if district and district not in ['[]', '']:
                # API返回了有效的区县信息
                # 检查是否为明显的非标准区域名称
                non_standard_districts = ['示范区', '开发区', '园区', '保税区', '试验区', '港区', '集聚区', '回族区', '车库', '城乡一体化', '商务区', '街道', '社区', '大道', '路', '工业区', '镇', '投资区', '物流园']
                is_non_standard = any(keyword in district for keyword in non_standard_districts)
                
                if is_non_standard:
                    # 如果API返回的是非标准区域，检查是否可以从地址中提取到标准区域
                    if extracted_district and extracted_district not in ['[]', '']:
                        # 检查提取的区域是否为标准区域
                        is_extracted_non_standard = any(keyword in extracted_district for keyword in non_standard_districts)
                        if not is_extracted_non_standard:
                            # 提取的区域是标准区域，优先使用
                            print(f"  Using district extracted from address (API returned non-standard): {extracted_district} (API: {district})")
                            district = extracted_district
                        else:
                            # 提取的区域也是非标准区域，记录警告但仍使用API结果
                            print(f"  Warning: Both API and extracted district are non-standard, using API result: {district} (extracted: {extracted_district})")
                    else:
                        # 无法从地址中提取标准区域，记录警告并使用API结果
                        print(f"  Warning: API returned non-standard district, no standard district found in address: {district}")
                else:
                    # API返回的是标准区域，直接使用
                    print(f"  Using API returned district (standard): {district}")
                    # 如果地址中也提取到了区县，记录对比信息
                    if extracted_district and extracted_district not in ['[]', '']:
                        print(f"  Note: Also found in address: {extracted_district}")
            else:
                # API没有返回有效的区县信息，尝试使用从地址中提取的信息
                if extracted_district and extracted_district not in ['[]', '']:
                    print(f"  API returned empty, using district extracted from address: {extracted_district}")
                    district = extracted_district
                else:
                    # 两者都没有有效的区县信息，使用城市信息作为备选
                    print(f"  No district from API or address, using city info: {city}")
                    district = city
            
            # 特殊处理：如果API返回的是市级信息，但地址中有区县信息，应该使用地址中的区县信息
            if district.endswith('市') and extracted_district and extracted_district not in ['[]', '']:
                # 检查地址中的区县信息是否为标准区域
                non_standard_districts = ['示范区', '开发区', '园区', '保税区', '试验区', '港区', '集聚区', '回族区', '车库', '城乡一体化', '商务区', '街道', '社区', '大道', '路', '工业区', '镇', '投资区', '物流园']
                is_extracted_non_standard = any(keyword in extracted_district for keyword in non_standard_districts)
                if not is_extracted_non_standard:
                    # 地址中的区县信息是标准区域，使用它
                    print(f"  Using district extracted from address (API returned city-level info): {extracted_district} (API: {district})")
                    district = extracted_district
                else:
                    # 地址中的区县信息也是非标准区域，记录警告但仍使用API结果
                    print(f"  Warning: API returned city-level info, but address contains non-standard district: {district} (address: {extracted_district})")
            
            return (province, city, district), True
        else:
            error_msg = results.get('info', f"API error: {results.get('status')}")
            # 当API返回错误时，尝试从地址中提取信息作为备选
            extracted_district = extract_district_from_address(location)
            if extracted_district:
                print(f"  API error, using district extracted from address: {extracted_district} (API error: {error_msg})")
                return ("", "", extracted_district), True
            else:
                # 如果地址中没有区县信息，尝试使用city信息
                print(f"  API error, no district in address, using city as fallback: {error_msg}")
                return ("", "", ""), False
    except Exception as e:
        # 当请求异常时，尝试从地址中提取信息作为备选
        extracted_district = extract_district_from_address(location)
        if extracted_district:
            print(f"  Request exception, using district extracted from address: {extracted_district} (exception: {str(e)})")
            return ("", "", extracted_district), True
        else:
            # 如果地址中没有区县信息，尝试使用city信息
            print(f"  Request exception, no district in address (exception: {str(e)})")
            return ("", "", ""), False

def get_zone(location):
    print(f"Querying location: {location}")
    
    # 首先使用高德地图API
    gaode_result, gaode_success = get_gaode_zone(location)
    
    # 然后使用百度地图API
    baidu_result, baidu_success = get_baidu_zone(location)
    
    # 从原始地址中提取区县信息作为参考
    extracted_district = extract_district_from_address(location)
    if extracted_district:
        print(f"  District extracted from address: {extracted_district}")
    
    # 比较两个API的"目的地区（县）"结果
    if gaode_success and baidu_success:
        # 两个API都成功返回，比较区县信息
        gaode_district = gaode_result[2] if len(gaode_result) > 2 else ""
        baidu_district = baidu_result[2] if len(baidu_result) > 2 else ""
        
        # 处理空值情况
        if not gaode_district and not baidu_district:
            # 两个API都返回空值，使用从地址中提取的信息
            if extracted_district:
                print(f"  Both APIs returned empty, using district extracted from address: {extracted_district}")
                result = list(gaode_result)
                result[2] = extracted_district
                return tuple(result), True
            else:
                print(f"  Both APIs returned empty and no district in address")
                return gaode_result, True
        elif not gaode_district:
            # 高德API返回空值，使用百度API的结果
            print(f"  Gaode API returned empty, using Baidu API result: {baidu_district}")
            return baidu_result, True
        elif not baidu_district:
            # 百度API返回空值，使用高德API的结果
            print(f"  Baidu API returned empty, using Gaode API result: {gaode_district}")
            return gaode_result, True
        elif gaode_district != baidu_district:
            # 记录不一致的情况（只在两个都有有效值且不相等时记录）
            print(f"  API discrepancy - Gaode: {gaode_district}, Baidu: {baidu_district}")
            
            # 当结果不一致时，优先考虑从地址中提取的信息
            if extracted_district:
                if extracted_district == gaode_district:
                    print(f"  Using Gaode API result as it matches address extraction: {gaode_district}")
                    return gaode_result, True
                elif extracted_district == baidu_district:
                    print(f"  Using Baidu API result as it matches address extraction: {baidu_district}")
                    return baidu_result, True
                else:
                    # 地址提取的信息与两个API都不匹配，优先使用高德地图的结果（保持原有逻辑）
                    print(f"  Address extraction differs from both APIs, using Gaode API result: {gaode_district}")
                    return gaode_result, True
            else:
                # 没有从地址中提取到信息，优先使用高德地图的结果（保持原有逻辑）
                print(f"  No address extraction, using Gaode API result: {gaode_district}")
                return gaode_result, True
        else:
            # 结果一致，优先使用高德地图的结果
            print(f"  Using Gaode API result (consistent results)")
            return gaode_result, True
    elif gaode_success:
        # 只有高德地图成功
        gaode_district = gaode_result[2] if len(gaode_result) > 2 else ""
        if (not gaode_district or gaode_district == "[]") and extracted_district:
            # 高德API返回空值或无效值，但地址中有区县信息
            print(f"  Gaode API returned empty/invalid, using district extracted from address: {extracted_district}")
            result = list(gaode_result)
            result[2] = extracted_district
            return tuple(result), True
        else:
            return gaode_result, True
    elif baidu_success:
        # 只有百度地图成功
        baidu_district = baidu_result[2] if len(baidu_result) > 2 else ""
        if (not baidu_district or baidu_district == "[]") and extracted_district:
            # 百度API返回空值或无效值，但地址中有区县信息
            print(f"  Baidu API returned empty/invalid, using district extracted from address: {extracted_district}")
            result = list(baidu_result)
            result[2] = extracted_district
            return tuple(result), True
        else:
            print(f"  Using Baidu API result as fallback")
            return baidu_result, True
    else:
        # 两个API都失败，尝试从地址中提取
        if extracted_district:
            print(f"  Both APIs failed, using district extracted from address: {extracted_district}")
            return ("", "", extracted_district), True
        else:
            print(f"  Both APIs failed and no district in address")
            return ("", "", ""), False

def test_specific_case():
    """测试特定案例：黑龙江省哈尔滨市松北区北站南路999号，交投万纬2号库"""
    print("=" * 60)
    print("测试特定案例")
    print("=" * 60)
    
    # 示例地址：黑龙江省哈尔滨市松北区北站南路999号，交投万纬2号库
    test_address = "黑龙江省哈尔滨市松北区北站南路999号，交投万纬2号库"
    print(f"测试地址: {test_address}")
    
    # 从地址中提取区县
    extracted_district = extract_district_from_address(test_address)
    print(f"从地址中提取的区县: {extracted_district}")
    
    # 获取高德API结果
    gaode_result, gaode_success = get_gaode_zone(test_address)
    print(f"高德API结果: {gaode_result}, 成功: {gaode_success}")
    
    # 获取百度API结果
    baidu_result, baidu_success = get_baidu_zone(test_address)
    print(f"百度API结果: {baidu_result}, 成功: {baidu_success}")
    
    # 获取综合结果
    final_result, final_success = get_zone(test_address)
    print(f"最终结果: {final_result}, 成功: {final_success}")
    
    print("\n分析：")
    print(f"  高德API返回: {gaode_result[2] if gaode_result else 'None'}")
    print(f"  百度API返回: {baidu_result[2] if baidu_result else 'None'}")
    print(f"  地址中提取: {extracted_district}")
    print(f"  实际正确区县: 松北区")
    
    print("\n当前逻辑问题：")
    print("  当百度API返回空值时，系统直接使用高德API的结果")
    print("  但地址中提取的区县（松北区）才是正确的")
    
    print("\n建议的解决方案：")
    print("  当百度API返回空值且高德API返回有效值时，")
    print("  如果地址中提取到了区县信息，应该优先使用地址中提取的区县")

if __name__ == "__main__":
    test_specific_case()