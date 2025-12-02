#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
简单的API处理逻辑测试脚本
"""

import sys
import os

# 添加当前目录到Python路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# 从主程序导入相关函数
from 艺康生成区县 import extract_district_from_address

def test_district_extraction():
    """测试区县提取逻辑"""
    print("测试区县提取逻辑:")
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
        extracted_district = extract_district_from_address(test_case)
        print(f"  提取的区县: {extracted_district}")

if __name__ == "__main__":
    test_district_extraction()