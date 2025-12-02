#!/usr/bin/env python
# -*- coding: utf-8 -*-

import requests
import json

def get_baidu_zone_detailed(location):
    """使用百度地图API获取地理编码信息（详细版）"""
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
        print("百度API返回的完整JSON:")
        print(json.dumps(results, ensure_ascii=False, indent=2))
        
        if results.get('status') == 0 and results.get('result'):
            # 百度地图返回的结果结构与高德不同
            result = results['result']
            address_components = result.get('addressComponent', {})
            
            print("\n地址组件详情:")
            for key, value in address_components.items():
                print(f"  {key}: {value}")
            
            province = str(address_components.get('province', ''))
            city = str(address_components.get('city', ''))
            district = str(address_components.get('district', ''))
            town = str(address_components.get('town', ''))  # 镇级信息
            
            print(f"\n解析结果:")
            print(f"  省: {province}")
            print(f"  市: {city}")
            print(f"  区县: {district}")
            print(f"  镇: {town}")
            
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
print("="*50)

# 使用百度地图API查询（详细版）
baidu_result, baidu_success = get_baidu_zone_detailed(test_address)

print("\n" + "="*50)
print("结论分析:")
if baidu_success:
    province, city, district = baidu_result
    print(f"百度API最终返回: 省={province}, 市={city}, 区县={district}")
    
    # 检查是否包含镇级信息
    # 注意：在实际的get_baidu_zone函数中，我们没有处理town字段
    # 这可能是导致信息不准确的原因之一
else:
    print("百度API查询失败")