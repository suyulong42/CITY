#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
测试API处理逻辑的脚本
"""

import sys
import os

# 添加当前目录到Python路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# 从主程序导入相关函数
from 艺康生成区县 import get_gaode_zone, get_baidu_zone, extract_district_from_address, write_log
import io

def create_mock_log():
    """创建一个模拟的日志文件"""
    return io.StringIO()

def test_api_handling():
    """测试API处理逻辑"""
    print("测试API处理逻辑:")
    print("=" * 50)
    
    # 测试用例
    test_cases = [
        "江苏省南京市江宁空港经济开发区苍穹路1号",
        "河南省许昌市建安许州路与许由路交叉口向南200米路西区许昌市胖东来实业有限公司东门",
        "辽宁省大连市大连金州区金发地市场（大连景年商贸有限公司）",
        "河南省郑州市河南郑州金水区正弘城姐弟俩门店",
        "四川省成都市龙泉驿经开区南五路1988号精益检测园1号厂房"
    ]
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"\n测试用例 {i}: {test_case}")
        
        # 创建模拟日志文件
        log_file = create_mock_log()
        
        # 测试高德API
        print("  高德API结果:")
        gaode_result, gaode_success = get_gaode_zone(test_case, log_file)
        if gaode_success:
            print(f"    省份: {gaode_result[0]}")
            print(f"    城市: {gaode_result[1]}")
            print(f"    区县: {gaode_result[2]}")
        else:
            print("    高德API调用失败")
            
        # 测试百度API
        print("  百度API结果:")
        baidu_result, baidu_success = get_baidu_zone(test_case, log_file)
        if baidu_success:
            print(f"    省份: {baidu_result[0]}")
            print(f"    城市: {baidu_result[1]}")
            print(f"    区县: {baidu_result[2]}")
        else:
            print("    百度API调用失败")
            
        # 测试地址提取
        print("  地址提取结果:")
        extracted_district = extract_district_from_address(test_case)
        print(f"    提取的区县: {extracted_district}")
        
        # 显示日志内容
        log_content = log_file.getvalue()
        if log_content:
            print("  日志信息:")
            # 只显示关键日志行
            for line in log_content.split('\n'):
                if any(keyword in line for keyword in ['Using', 'API returned', 'district extracted', 'Warning']):
                    print(f"    {line.strip()}")

if __name__ == "__main__":
    test_api_handling()