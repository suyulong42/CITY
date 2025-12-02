#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import requests
import re

def extract_district_from_address(address):
    """从地址中提取标准区县信息"""
    # 标准的区县后缀 
    district_suffixes = ['县', '区', '旗', '自治县', '自治旗', '县级市']
    
    # 非标准区域关键词
    non_standard_keywords = ['商务区', '开发区', '街道', '社区', '大道', '路', '工业区', '镇', '示范区', '保税区', '试验区', '港区', '集聚区', '车库', '城乡一体化', '投资区', '物流园', '园区', '经济区', '产业聚集区', '经开区']
    
    # 尝试从地址中直接提取标准区县名称
    for suffix in district_suffixes:
        # 查找形如"xx县"、"xx区"等标准模式
        # 使用简单的正则表达式来匹配可能的区县名
        pattern = r'[^省市自治区盟]{1,10}' + suffix
        matches = re.findall(pattern, address)
        if matches:
            # 检查匹配的名称是否合理（避免匹配到"商务区"等非标准名称）
            for match in matches:
                # 只有当名称长度合理且不包含明显的非区县词汇时才返回
                if 2 <= len(match.replace(suffix, '')) <= 12:  # 增加长度限制以适应复杂情况
                    # 检查是否包含非标准区域词汇
                    if not any(keyword in match for keyword in non_standard_keywords):
                        # 特殊处理：对于像"大连金州区"这样的情况，我们需要提取最后的区县名
                        # 检查匹配项是否包含"市"字，如果包含则分割取后半部分
                        if '市' in match and match.endswith(suffix):
                            parts = match.split('市')
                            if len(parts) >= 2 and parts[-1]:
                                return parts[-1]
                        # 特殊处理：对于像"河南郑州金水区"这样的情况，我们需要提取最后的区县名
                        elif '省' in match and match.endswith(suffix):
                            parts = match.split('省')
                            if len(parts) >= 2:
                                sub_parts = parts[-1].split('市')
                                if len(sub_parts) >= 2 and sub_parts[-1]:
                                    return sub_parts[-1]
                                elif len(sub_parts) == 1 and sub_parts[0]:
                                    return sub_parts[0]
                        return match
                    else:
                        # 如果包含非标准区域词汇，尝试提取其中的标准部分
                        # 例如："温县产业聚集区" 应该提取为 "温县"
                        district_name = match
                        for keyword in non_standard_keywords:
                            if keyword in district_name:
                                # 移除非标准关键词，看看是否剩下标准的区县名
                                cleaned_name = district_name.replace(keyword, '')
                                # 如果清理后的名称仍然以标准后缀结尾，则返回
                                for suf in district_suffixes:
                                    if cleaned_name.endswith(suf):
                                        return cleaned_name
                                
                        # 特殊处理：如果匹配的是"区"但包含了非标准关键词，尝试提取前面的部分
                        if suffix == '区' and '区' in match:
                            # 查找最后一个"区"字的位置
                            last_qu_pos = match.rfind('区')
                            if last_qu_pos > 0:
                                potential_district = match[:last_qu_pos] + '区'
                                # 检查这个潜在的区名是否不包含非标准关键词
                                if not any(keyword in potential_district for keyword in non_standard_keywords):
                                    return potential_district
                        
                        # 特殊处理：对于像"龙泉驿经开区"这样的情况，尝试提取前缀作为区名
                        if suffix == '区' and len(match) > 2:
                            # 先尝试直接匹配常见的区名前缀
                            # 查找非标准关键词在匹配中的位置
                            for keyword in non_standard_keywords:
                                if keyword in match:
                                    # 找到非标准关键词的位置
                                    keyword_pos = match.find(keyword)
                                    if keyword_pos > 0:  # 确保前面有内容
                                        # 提取非标准关键词前面的部分，然后直接加上"区"
                                        prefix = match[:keyword_pos]
                                        potential_district = prefix + '区'
                                        # 检查是否是合理的区名
                                        if 2 <= len(prefix) <= 10:
                                            # 再次检查这个区名是否不包含其他非标准关键词
                                            if not any(k in potential_district for k in non_standard_keywords):
                                                return potential_district
                            
                            # 如果上面的方法不工作，从后往前查找可能的区名
                            # 特别处理"龙泉驿经开区"这类情况
                            if '经开区' in match:
                                # 查找"经开区"前面的部分，直接加上"区"
                                jingkaiqu_pos = match.find('经开区')
                                if jingkaiqu_pos > 0:
                                    prefix = match[:jingkaiqu_pos]
                                    potential_district = prefix + '区'
                                    if 2 <= len(prefix) <= 10:
                                        if not any(k in potential_district for k in non_standard_keywords):
                                            return potential_district
                            
                            # 如果上面的方法不工作，从后往前查找可能的区名
                            for i in range(len(match)-1, 0, -1):
                                potential_district = match[:i] + '区'
                                # 检查这个潜在的区名是否不包含非标准关键词
                                if not any(keyword in potential_district for keyword in non_standard_keywords):
                                    # 检查是否是合理的区名（长度合适）
                                    if 2 <= len(potential_district.replace('区', '')) <= 10:
                                        return potential_district
    
    # 如果没有找到标准区县名称，尝试匹配常见的县级市
    # 特别处理一些常见的县级市，如余姚、九寨沟等
    county_level_cities = ['九寨沟', '晋江']
    for city in county_level_cities:
        if city in address:
            return city + "市"  # 晉江是县级市
    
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
            
            print(f"  Gaode API returned: province={province}, city={city}, district={district}")
            return (province, city, district), True
        else:
            error_msg = results.get('info', f"API error: {results.get('status')}")
            print(f"  Gaode API error: {error_msg}")
            return ("", "", ""), False
    except Exception as e:
        print(f"  Gaode API request exception: {str(e)}")
        return ("", "", ""), False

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
                # 如果没有区县信息，返回空值而不是城市信息
                print(f"  Baidu API returned empty district")
                return (province, city, ""), True
        else:
            error_msg = results.get('msg', f"API error: {results.get('status')}")
            print(f"  Baidu API error: {error_msg}")
            return ("", "", ""), False
    except Exception as e:
        print(f"  Baidu API request exception: {str(e)}")
        return ("", "", ""), False

def test_issue_1():
    """测试问题1：为什么高德API也抓不到区"""
    print("=" * 60)
    print("测试问题1：为什么高德API也抓不到区")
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
    
    print()

def test_issue_2():
    """测试问题2：百度API为空时应该使用高德API结果"""
    print("=" * 60)
    print("测试问题2：百度API为空时应该使用高德API结果")
    print("=" * 60)
    
    # 示例地址：黑龙江省哈尔滨市松北区北站南路999号，交投万纬2号库
    test_address = "黑龙江省哈尔滨市松北区北站南路999号，交投万纬2号库"
    print(f"测试地址: {test_address}")
    
    # 从地址中提取区县
    extracted_district = extract_district_from_address(test_address)
    print(f"从地址中提取的区县: {extracted_district}")
    
    print("根据用户描述：")
    print("  地址内包含: 松北区")
    print("  高德API返回: 呼兰区")
    print("  百度API返回: 空")
    print("  正确结果应该是: 使用高德API的呼兰区（因为百度为空，直接使用高德结果）")
    print()
    
    # 获取高德API结果
    gaode_result, gaode_success = get_gaode_zone(test_address)
    print(f"高德API实际结果: {gaode_result}, 成功: {gaode_success}")
    
    # 获取百度API结果
    baidu_result, baidu_success = get_baidu_zone(test_address)
    print(f"百度API实际结果: {baidu_result}, 成功: {baidu_success}")
    
    print()

if __name__ == "__main__":
    test_issue_1()
    test_issue_2()