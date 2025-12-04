#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
修复地址冲突问题的方案

问题分析：
对于地址"浙江省金华市丽水市莲都区南明山街道惠民街963号交普丽水物流园"
1. 高德API根据"金华市"返回了"义乌市"（因为义乌市属于金华市管辖）
2. 百度API返回为空
3. 代码从地址中提取到了"莲都区"
4. 但最终结果却是"义乌市"而不是"莲都区"

问题原因：
在[get_zone](file:///d:/project/CITY/%E8%89%BA%E5%BA%B7%E7%94%9F%E6%88%90%E5%8C%BA%E5%8E%BF.py#L168-L304)函数中，当只有高德API成功时（第262行），代码没有充分考虑地址中提取的信息。
当前逻辑只在高德API返回空值或提取到的是县级市时才使用地址中提取的信息，
但没有处理API返回结果与地址中提取信息冲突的情况。

修复方案：
在只有高德API成功的情况下，增加冲突检测逻辑：
1. 如果高德API返回的区县与地址中提取的区县不一致
2. 且地址中提取的区县是标准的区县名称（不是非标准区域）
3. 则优先使用地址中提取的区县
"""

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

def fixed_get_zone_logic_demo():
    """演示修复后的逻辑"""
    # 模拟冲突地址
    conflict_address = "浙江省金华市丽水市莲都区南明山街道惠民街963号交普丽水物流园"
    
    print("修复方案演示:")
    print("="*60)
    print(f"处理地址: {conflict_address}")
    
    # 模拟API返回结果
    gaode_result = ("浙江省", "金华市", "义乌市")  # 高德API根据金华市返回义乌市
    baidu_result = ("", "", "")  # 百度API返回空
    
    # 从地址中提取区县
    extracted_district = extract_district_from_address(conflict_address)
    
    print(f"\nAPI返回结果:")
    print(f"  高德API: 省={gaode_result[0]}, 市={gaode_result[1]}, 区县={gaode_result[2]}")
    print(f"  百度API: 省={baidu_result[0]}, 市={baidu_result[1]}, 区县={baidu_result[2]}")
    print(f"  地址提取: {extracted_district}")
    
    # 修复后的逻辑
    print(f"\n修复后的处理逻辑:")
    
    # 1. 检查API是否成功
    gaode_success = True  # 假设高德API成功
    baidu_success = False  # 假设百度API失败
    
    if gaode_success and not baidu_success:
        # 只有高德API成功
        gaode_district = gaode_result[2]
        
        print(f"  检测到只有高德API成功")
        print(f"  高德API返回区县: {gaode_district}")
        print(f"  地址中提取区县: {extracted_district}")
        
        # 2. 检查是否存在冲突
        if extracted_district and gaode_district != extracted_district:
            print(f"  检测到API结果与地址提取结果冲突")
            
            # 3. 检查地址中提取的区县是否为标准区县名称
            # (这里我们假设extract_district_from_address已经做了这个检查)
            print(f"  地址中提取的'{extracted_district}'是标准区县名称")
            
            # 4. 优先使用地址中提取的区县
            final_result = list(gaode_result)
            final_result[2] = extracted_district
            print(f"  修复后结果: 省={final_result[0]}, 市={final_result[1]}, 区县={final_result[2]}")
            print(f"  ✓ 正确处理了地址冲突，使用地址中提取的区县")
        else:
            print(f"  无冲突，使用高德API结果")
            final_result = gaode_result
            
    print(f"\n结论:")
    print(f"  原代码返回: 义乌市")
    print(f"  修复后应返回: 莲都区")
    print(f"  这样就正确处理了地址中的冲突信息")

# 运行演示
if __name__ == "__main__":
    fixed_get_zone_logic_demo()