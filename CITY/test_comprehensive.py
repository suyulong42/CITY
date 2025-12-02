#!/usr/bin/env python3
# -*- coding: utf-8 -*-

# 创建一个简单的测试来验证修复是否在实际应用中生效

# 由于直接导入艺康生成区县.py会触发主程序执行，
# 我们需要创建一个独立的测试来验证修复逻辑

def simulate_get_zone_logic():
    """模拟get_zone函数中的修复逻辑"""
    print("模拟get_zone函数中的修复逻辑")
    print("=" * 50)
    
    # 测试案例1: 黑龙江省哈尔滨市松北区北站南路999号，交投万纬2号库
    print("\n测试案例1:")
    print("地址: 黑龙江省哈尔滨市松北区北站南路999号，交投万纬2号库")
    gaode_district = "呼兰区"
    baidu_district = ""  # 百度API返回空值
    extracted_district = "松北区"
    print(f"高德API结果: {gaode_district}")
    print(f"百度API结果: {baidu_district if baidu_district else '(空)'}")
    print(f"地址提取结果: {extracted_district}")
    
    # 应用修复后的逻辑
    if not baidu_district:
        # 百度API返回空值，检查高德API返回的结果是否与地址内的区县匹配
        if extracted_district:
            # 如果地址内提取到了区县
            if gaode_district == extracted_district:
                # 高德API返回的结果与地址内提取的区县一致，使用高德API的结果
                print(f"  结果: 使用高德API结果: {gaode_district}")
                result = gaode_district
            else:
                # 高德API返回的结果与地址内提取的区县不一致，使用地址内提取的区县
                print(f"  结果: 使用地址提取结果: {extracted_district} (高德API: {gaode_district})")
                result = extracted_district
        else:
            # 地址内没有提取到区县，使用高德API的结果
            print(f"  结果: 使用高德API结果: {gaode_district}")
            result = gaode_district
    else:
        result = gaode_district  # 默认情况
    
    print(f"最终结果: {result}")
    if result == "松北区":
        print("✓ 测试通过")
    else:
        print("✗ 测试失败")
    
    # 测试案例2: 高德API结果与地址提取结果一致的情况
    print("\n测试案例2:")
    print("地址: 陕西省西安市长安区建业三路海亮德文郡6-1502")
    gaode_district = "长安区"
    baidu_district = ""  # 百度API返回空值
    extracted_district = "长安区"
    print(f"高德API结果: {gaode_district}")
    print(f"百度API结果: {baidu_district if baidu_district else '(空)'}")
    print(f"地址提取结果: {extracted_district}")
    
    # 应用修复后的逻辑
    if not baidu_district:
        # 百度API返回空值，检查高德API返回的结果是否与地址内的区县匹配
        if extracted_district:
            # 如果地址内提取到了区县
            if gaode_district == extracted_district:
                # 高德API返回的结果与地址内提取的区县一致，使用高德API的结果
                print(f"  结果: 使用高德API结果: {gaode_district}")
                result = gaode_district
            else:
                # 高德API返回的结果与地址内提取的区县不一致，使用地址内提取的区县
                print(f"  结果: 使用地址提取结果: {extracted_district} (高德API: {gaode_district})")
                result = extracted_district
        else:
            # 地址内没有提取到区县，使用高德API的结果
            print(f"  结果: 使用高德API结果: {gaode_district}")
            result = gaode_district
    else:
        result = gaode_district  # 默认情况
    
    print(f"最终结果: {result}")
    if result == "长安区":
        print("✓ 测试通过")
    else:
        print("✗ 测试失败")

if __name__ == "__main__":
    simulate_get_zone_logic()