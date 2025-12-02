#!/usr/bin/env python
# -*- coding: utf-8 -*-

import requests
import json

def get_gaode_zone_detailed(location):
    """使用高德地图API获取地理编码信息（详细版）"""
    print(f"正在查询高德地图API: {location}")
    url = 'https://restapi.amap.com/v3/geocode/geo?'
    key = '12edb93cd8a282b19bdc3525ad3d1a8a'  # 请确认Key有效
    link = f'{url}address={location}&key={key}'

    try:
        response = requests.get(link, timeout=10)
        response.raise_for_status()  # 检查HTTP状态

        results = response.json()
        print("高德API返回的完整JSON:")
        print(json.dumps(results, ensure_ascii=False, indent=2))
        
        if results.get('status') == '1' and results.get('geocodes'):
            geocode = results['geocodes'][0]
            
            print("\n地理编码详情:")
            for key, value in geocode.items():
                print(f"  {key}: {value}")
            
            province = str(geocode.get('province', ''))
            city = str(geocode.get('city', ''))
            district = str(geocode.get('district', ''))
            township = str(geocode.get('township', ''))  # 镇级信息
            
            print(f"\n解析结果:")
            print(f"  省: {province}")
            print(f"  市: {city}")
            print(f"  区县: {district}")
            print(f"  镇: {township}")
            
            return (province, city, district), True
        else:
            error_msg = results.get('info', f"API error: {results.get('status')}")
            print(f"  高德API错误: {error_msg}")
            return ("", "", ""), False
    except Exception as e:
        print(f"  高德API请求异常: {str(e)}")
        return ("", "", ""), False

# 测试地址
test_address = "甘肃省兰州市中川机场233号甘肃东航航食"

print("测试地址:", test_address)
print("="*50)

# 使用高德地图API查询（详细版）
gaode_result, gaode_success = get_gaode_zone_detailed(test_address)

print("\n" + "="*50)
print("结论分析:")
if gaode_success:
    province, city, district = gaode_result
    print(f"高德API最终返回: 省={province}, 市={city}, 区县={district}")
else:
    print("高德API查询失败")