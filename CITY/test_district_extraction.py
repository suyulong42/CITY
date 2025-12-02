#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
专门测试区县提取逻辑的脚本
"""

import sys
import os
import re

# 添加当前目录到Python路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from 艺康生成区县 import extract_district_from_address

def test_district_extraction():
    """测试从地址中提取区县的逻辑"""
    print("测试从地址中提取区县的逻辑:")
    print("=" * 50)
    
    # 测试用例
    test_cases = [
        "辽宁省大连市大连金州区金发地市场（大连景年商贸有限公司）",
        "河南省郑州市河南郑州金水区正弘城姐弟俩门店", 
        "河南省焦作市温县产业聚集区鑫源路东段蜜雪冰城分拨中心幸运咖仓库",
        "四川省成都市龙泉驿经开区南五路1988号精益检测园1号厂房",
        "广西壮族自治区南宁市（常温）良庆区海德路15号信泰物流园C3仓，17377114512"
    ]
    
    expected_results = [
        "金州区",
        "金水区", 
        "温县",
        "龙泉驿区",
        "（常温）良庆区"
    ]
    
    for i, (test_case, expected) in enumerate(zip(test_cases, expected_results)):
        result = extract_district_from_address(test_case)
        status = "✓" if result == expected else "✗"
        print(f"{status} 测试用例 {i+1}:")
        print(f"  地址: {test_case}")
        print(f"  提取结果: {result}")
        print(f"  期望结果: {expected}")
        print()

if __name__ == "__main__":
    test_district_extraction()