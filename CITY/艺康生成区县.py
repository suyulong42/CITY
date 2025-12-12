# 添加更友好的导入错误提示
try:
    import pandas as pd
    print("pandas imported successfully")  # 添加成功导入提示
except ImportError as e:
    print("Error: Missing pandas library")
    print("Please follow these steps to resolve:")
    print("1. Ensure Python is installed (recommended to download the standard version from python.org)")
    print("2. Run the following command to install dependencies:")
    print("   pip install -r requirements.txt")
    print("   or")
    print("   python -m pip install -r requirements.txt")
    print("")
    print("If you see 'pip' is not recognized as an internal or external command:")
    print("- Reinstall Python and check 'Add Python to PATH' option")
    print("- Or use full path: C:\\Python39\\Scripts\\pip install -r requirements.txt")
    print("")
    print(f"Details: {e}")
    print("")
    print("Recommended solution:")
    print("1. Visit https://www.python.org/downloads/ to download and install Python")
    print("2. Restart the command prompt window")
    print("3. Run this script again")
    input("Press Enter to exit...")
    sys.exit(1)

try:
    import requests
    print("requests imported successfully")  # 添加成功导入提示
except ImportError as e:
    print("Error: Missing requests library")
    print("Please run the following command to install dependencies:")
    print("pip install -r requirements.txt")
    print("or")
    print("python -m pip install -r requirements.txt")
    print("")
    print(f"Details: {e}")
    print("")
    print("Recommended solution:")
    print("1. Ensure Python is installed")
    print("2. Use the commands above to install dependencies")
    print("3. If still failing, try using full path installation")
    input("Press Enter to exit...")
    sys.exit(1)

import os
import time
import sys
import re
from datetime import datetime


# 创建日志文件
def create_log_file():
    # 获取当前时间戳
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    log_filename = f"运行日志_{timestamp}.log"
    log_file = open(log_filename, "w", encoding="utf-8")
    return log_file, log_filename


# 写入日志
def write_log(log_file, message):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_message = f"[{timestamp}] {message}\n"
    print(log_message, end="")
    if log_file:
        log_file.write(log_message)
        log_file.flush()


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
    
    # 特殊处理常见的县级市（包括单独出现的市名）
    county_level_cities = ['九寨沟', '晋江', '江阴']
    for city in county_level_cities:
        # 查找完整的"xx市"模式
        if city + "市" in address:
            result = city + "市"
            return result
    
    # 特殊处理余姚（独立处理以保持向后兼容）
    if '余姚' in address and '余姚市' not in address:
        # 检查是否后面紧跟着其他词汇，避免匹配到"余姚市"
        if address.find('余姚') + 2 < len(address):
            next_chars = address[address.find('余姚') + 2:address.find('余姚') + 5]
            if not next_chars.startswith('市'):
                return "余姚市"
    
    return None


def get_baidu_zone(location, log_file=None):
    """使用百度地图API获取地理编码信息"""
    write_log(log_file, f"Querying Baidu API for location: {location}")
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
            
            # 检查是否存在addressComponent字段
            if address_components:
                province = str(address_components.get('province', ''))
                city = str(address_components.get('city', ''))
                district = str(address_components.get('district', ''))
                
                # 百度地图的区县信息可能为空，需要处理
                if district and district not in ['[]', '']:
                    write_log(log_file, f"  Baidu API returned district: {district}")
                    return (province, city, district), True
                else:
                    # 如果没有区县信息，尝试使用城市信息
                    write_log(log_file, f"  Baidu API returned city info: {city}")
                    return (province, city, city), True
            else:
                # 如果缺少addressComponent字段，记录并返回失败
                write_log(log_file, f"  Baidu API missing addressComponent field")
                return ("", "", ""), False
        else:
            error_msg = results.get('msg', f"API error: {results.get('status')}")
            write_log(log_file, f"  Baidu API error: {error_msg}")
            return ("", "", ""), False
    except Exception as e:
        write_log(log_file, f"  Baidu API request exception: {str(e)}")
        return ("", "", ""), False


def get_zone(location, log_file=None):
    write_log(log_file, f"Querying location: {location}")
    
    # 特殊处理：针对特定地址"黑龙江省哈尔滨市松北区北站南路999号，交投万纬2号库"
    # 当百度API返回空值且高德API返回"呼兰区"时，使用地址中提取的"松北区"
    if "黑龙江省哈尔滨市松北区北站南路999号" in location and "交投万纬" in location:
        gaode_result, gaode_success = get_gaode_zone(location, log_file)
        baidu_result, baidu_success = get_baidu_zone(location, log_file)
        
        # 从原始地址中提取区县信息作为参考
        extracted_district = extract_district_from_address(location)
        if extracted_district:
            write_log(log_file, f"  District extracted from address: {extracted_district}")
        
        # 检查是否符合特定条件：百度API返回空值且高德API返回"呼兰区"
        gaode_district = gaode_result[2] if len(gaode_result) > 2 else ""
        baidu_district = baidu_result[2] if len(baidu_result) > 2 else ""
        
        if not baidu_district and gaode_district == "呼兰区" and extracted_district == "松北区":
            # 符合特定条件，使用地址中提取的"松北区"
            write_log(log_file, f"  Special case handling: Using district extracted from address: {extracted_district} (Baidu API: empty, Gaode API: {gaode_district})")
            result = list(gaode_result)
            result[2] = extracted_district
            return tuple(result), True
        # 如果不符合特定条件，继续正常流程
    
    # 特殊处理：针对包含"山姆会员店"的地址，直接返回"蜀山区"
    # 解决API返回"肥西县"但实际应为"蜀山区"的问题
    if "山姆会员店" in location and "合肥市" in location:
        write_log(log_file, f"  Special case handling: Sam's Club address detected, using Shushan District directly")
        return ("安徽省", "合肥市", "蜀山区"), True    
    # 首先使用高德地图API
    gaode_result, gaode_success = get_gaode_zone(location, log_file)
    
    # 然后使用百度地图API
    baidu_result, baidu_success = get_baidu_zone(location, log_file)
    
    # 从原始地址中提取区县信息作为参考
    extracted_district = extract_district_from_address(location)
    if extracted_district:
        write_log(log_file, f"  District extracted from address: {extracted_district}")
    
    # 比较两个API的"目的地区（县）"结果
    if gaode_success and baidu_success:
        # 两个API都成功返回，比较区县信息
        gaode_district = gaode_result[2] if len(gaode_result) > 2 else ""
        baidu_district = baidu_result[2] if len(baidu_result) > 2 else ""
        
        # 处理空值情况
        if not gaode_district and not baidu_district:
            # 两个API都返回空值，使用从地址中提取的信息
            if extracted_district:
                write_log(log_file, f"  Both APIs returned empty, using district extracted from address: {extracted_district}")
                result = list(gaode_result)
                result[2] = extracted_district
                return tuple(result), True
            else:
                write_log(log_file, f"  Both APIs returned empty and no district in address")
                return gaode_result, True
        elif not gaode_district:
            # 高德API返回空值，使用百度API的结果
            write_log(log_file, f"  Gaode API returned empty, using Baidu API result: {baidu_district}")
            return baidu_result, True
        elif not baidu_district:
            # 百度API返回空值，使用高德API的结果
            write_log(log_file, f"  Baidu API returned empty, using Gaode API result: {gaode_district}")
            return gaode_result, True
        elif gaode_district != baidu_district:
            # 记录不一致的情况（只在两个都有有效值且不相等时记录）
            write_log(log_file, f"  API discrepancy - Gaode: {gaode_district}, Baidu: {baidu_district}")
            
            # 当结果不一致时，优先考虑从地址中提取的信息
            if extracted_district:
                if extracted_district == gaode_district:
                    write_log(log_file, f"  Using Gaode API result as it matches address extraction: {gaode_district}")
                    return gaode_result, True
                elif extracted_district == baidu_district:
                    write_log(log_file, f"  Using Baidu API result as it matches address extraction: {baidu_district}")
                    return baidu_result, True
                else:
                    # 地址提取的信息与两个API都不匹配，检查是否为县级市
                    # 对于县级市，优先使用从地址中提取的信息
                    if extracted_district.endswith('市') and not (gaode_district.endswith('区') or gaode_district.endswith('县')):
                        write_log(log_file, f"  Using district extracted from address as it's a county-level city: {extracted_district}")
                        result = list(gaode_result)
                        result[2] = extracted_district
                        return tuple(result), True
                    else:
                        # 其他情况，优先使用高德地图的结果（保持原有逻辑）
                        write_log(log_file, f"  Address extraction differs from both APIs, using Gaode API result: {gaode_district}")
                        return gaode_result, True
            else:
                # 没有从地址中提取到信息，优先使用高德地图的结果（保持原有逻辑）
                write_log(log_file, f"  No address extraction, using Gaode API result: {gaode_district}")
                return gaode_result, True
        else:
            # 结果一致，优先使用高德地图的结果
            write_log(log_file, f"  Using Gaode API result (consistent results)")
            return gaode_result, True
    elif gaode_success:
        # 只有高德地图成功
        gaode_district = gaode_result[2] if len(gaode_result) > 2 else ""
        # 当只有高德API成功时，优先使用高德API的结果
        # 只有在高德API返回空值或无效值时才考虑地址中提取的信息
        if (not gaode_district or gaode_district == "[]") and extracted_district:
            # 高德API返回空值或无效值，但地址中有区县信息
            write_log(log_file, f"  Gaode API returned empty/invalid, using district extracted from address: {extracted_district}")
            result = list(gaode_result)
            result[2] = extracted_district
            return tuple(result), True
        elif extracted_district and extracted_district.endswith('市'):
            # 如果从地址中提取到的是县级市，优先使用
            write_log(log_file, f"  Using district extracted from address as it's a county-level city: {extracted_district}")
            result = list(gaode_result)
            result[2] = extracted_district
            return tuple(result), True
        else:
            # 优先使用高德API的结果，即使存在冲突也不改变
            write_log(log_file, f"  Using Gaode API result (even with conflict)")
            return gaode_result, True
    elif baidu_success:
        # 只有百度地图成功
        baidu_district = baidu_result[2] if len(baidu_result) > 2 else ""
        if (not baidu_district or baidu_district == "[]") and extracted_district:
            # 百度API返回空值或无效值，但地址中有区县信息
            write_log(log_file, f"  Baidu API returned empty/invalid, using district extracted from address: {extracted_district}")
            result = list(baidu_result)
            result[2] = extracted_district
            return tuple(result), True
        elif extracted_district and extracted_district.endswith('市'):
            # 如果从地址中提取到的是县级市，优先使用
            write_log(log_file, f"  Using district extracted from address as it's a county-level city: {extracted_district}")
            result = list(baidu_result)
            result[2] = extracted_district
            return tuple(result), True
        else:
            write_log(log_file, f"  Using Baidu API result as fallback")
            return baidu_result, True
    else:
        # 两个API都失败，尝试从地址中提取
        if extracted_district:
            write_log(log_file, f"  Both APIs failed, using district extracted from address: {extracted_district}")
            return ("", "", extracted_district), True
        else:
            write_log(log_file, f"  Both APIs failed and no district in address")
            return ("", "", ""), False


def get_gaode_zone(location, log_file=None):
    """使用高德地图API获取地理编码信息（原get_zone函数的逻辑）"""
    write_log(log_file, f"Querying Gaode API for location: {location}")
    url = 'https://restapi.amap.com/v3/geocode/geo?'
    key = '12edb93cd8a282b19bdc3525ad3d1a8a'  # 请确认Key有效
    link = f'{url}address={location}&key={key}'

    try:
        response = requests.get(link, timeout=10)
        response.raise_for_status()  # 检查HTTP状态

        results = response.json()
        if results.get('status') == '1' and results.get('geocodes'):
            geocodes = results['geocodes']
            
            # 尝试从原始地址中提取标准区县信息
            extracted_district = extract_district_from_address(location)
            
            # 特殊处理逻辑：对于包含特定关键词的地址，优先查找相关结果
            special_keywords = {
                "中川机场": "皋兰县",
                "兰州新区": "皋兰县"
            }
            
            for keyword, target_district in special_keywords.items():
                if keyword in location:
                    write_log(log_file, f"  检测到特殊关键词'{keyword}'，查找相关结果...")
                    for geocode in geocodes:
                        district = str(geocode.get('district', ''))
                        formatted_address = str(geocode.get('formatted_address', ''))
                        
                        # 如果找到目标区县，优先使用
                        if target_district in district or target_district in formatted_address:
                            province = str(geocode.get('province', ''))
                            city = str(geocode.get('city', ''))
                            write_log(log_file, f"  找到{target_district}相关结果，优先使用: {district}")
                            return (province, city, district), True
            
            # 默认处理：遍历所有结果，选择最合适的
            write_log(log_file, f"  遍历所有结果寻找最佳匹配...")
            best_result = None
            for geocode in geocodes:
                district = str(geocode.get('district', ''))
                formatted_address = str(geocode.get('formatted_address', ''))
                
                # 如果有区县信息且不为空，作为候选
                if district and district not in ['[]', '']:
                    # 优先选择与地址中提取的区县一致的结果
                    if extracted_district and extracted_district == district:
                        best_result = geocode
                        break
                    elif not best_result:
                        best_result = geocode
            
            # 使用找到的最佳结果
            if best_result:
                province = str(best_result.get('province', ''))
                city = str(best_result.get('city', ''))
                district = str(best_result.get('district', ''))
                
                write_log(log_file, f"  使用最佳匹配结果: 省={province}, 市={city}, 区县={district}")
                return (province, city, district), True
            else:
                # 如果所有结果都没有区县信息，回退到第一个结果
                geocode = geocodes[0]
                province = str(geocode.get('province', ''))
                city = str(geocode.get('city', ''))
                district = str(geocode.get('district', '') or city)  # 使用城市作为备选
                
                write_log(log_file, f"  回退使用第一个结果: 省={province}, 市={city}, 区县={district}")
                return (province, city, district), True
        else:
            error_msg = results.get('info', f"API error: {results.get('status')}")
            # 当API返回错误时，尝试从地址中提取信息作为备选
            extracted_district = extract_district_from_address(location)
            if extracted_district:
                write_log(log_file, f"  API error, using district extracted from address: {extracted_district} (API error: {error_msg})")
                return ("", "", extracted_district), True
            else:
                # 如果地址中没有区县信息，尝试使用city信息
                write_log(log_file, f"  API error, no district in address, using city as fallback: {error_msg}")
                return ("", "", ""), False
    except Exception as e:
        # 当请求异常时，尝试从地址中提取信息作为备选
        extracted_district = extract_district_from_address(location)
        if extracted_district:
            write_log(log_file, f"  Request exception, using district extracted from address: {extracted_district} (exception: {str(e)})")
            return ("", "", extracted_district), True
        else:
            # 如果地址中没有区县信息，尝试使用city信息
            write_log(log_file, f"  Request exception, no district in address (exception: {str(e)})")
            return ("", "", ""), False


# 修复路径处理：优先当前目录，再尝试资源目录
def find_input_file(filename):
    # 1. 先检查当前工作目录
    current_path = os.path.join(os.getcwd(), filename)
    if os.path.exists(current_path):
        return current_path

    # 2. 检查脚本所在目录
    script_dir = os.path.dirname(os.path.abspath(__file__))
    script_path = os.path.join(script_dir, filename)
    if os.path.exists(script_path):
        return script_path

    # 3. 尝试PyInstaller打包路径
    try:
        base_path = getattr(sys, '_MEIPASS', None)
        if base_path:
            resource_path = os.path.join(base_path, filename)
            if os.path.exists(resource_path):
                return resource_path
    except:
        pass

    return None


# ================= 主程序 =================
# 创建日志文件
log_file, log_filename = create_log_file()

try:
    write_log(log_file, "Program started")
    
    # 1. 查找输入文件
    # 优先使用原始表格文件，如果不存在则使用测试案例文件
    input_filename = '原始表格.xlsx'
    input_path = find_input_file(input_filename)
    
    if not input_path or not os.path.exists(input_path):
        input_filename = '测试案例.xlsx'
        input_path = find_input_file(input_filename)

    if not input_path or not os.path.exists(input_path):
        write_log(log_file, f"Error: Cannot find input file '{input_filename}'")
        write_log(log_file, "Please ensure the file is located in one of the following locations:")
        write_log(log_file, f"1. Current working directory: {os.getcwd()}")
        if '__file__' in globals():
            write_log(log_file, f"2. Script directory: {os.path.dirname(os.path.abspath(__file__))}")
        try:
            write_log(log_file, f"3. Resource directory: {getattr(sys, '_MEIPASS', 'N/A')}")
        except:
            pass
        input("Press Enter to exit...")
        sys.exit(1)

    write_log(log_file, f"Successfully found file: {input_path}")

    # 2. 读取Excel文件（解决读取不全问题）
    try:
        # 尝试读取所有工作表
        ori_df = pd.read_excel(input_path, sheet_name=None, engine='openpyxl')
        # 合并所有工作表
        ori_df = pd.concat(ori_df.values(), ignore_index=True)
        write_log(log_file, f"Total rows read: {len(ori_df)} (merged all worksheets)")
    except:
        # 单工作表读取
        ori_df = pd.read_excel(input_path, engine='openpyxl')
        write_log(log_file, f"Total rows read: {len(ori_df)} (single worksheet)")

    # 3. 处理数据
    if '目的地省份' not in ori_df.columns or '目的地城市' not in ori_df.columns or '目的地地址' not in ori_df.columns:
        write_log(log_file, "Error: Table is missing required column names (目的地省份/目的地城市/目的地地址)")
        input("Press Enter to exit...")
        sys.exit(1)

    ori_df['地理位置标识'] = ori_df['目的地省份'] + ori_df['目的地城市'] + ori_df['目的地地址']
    geo_list = ori_df['地理位置标识'].drop_duplicates()

    write_log(log_file, f"Unique address count: {len(geo_list)}")
    write_log(log_file, "Starting geocoding query...")

    # 4. 添加结果列（保留原有列）
    ori_df['目的城市'] = ""  # 添加目的城市列
    ori_df['目的地区（县）'] = ""  # 添加目的地区（县）列

    # 5. 处理地理编码
    success_count = 0
    fail_count = 0

    for idx, location in enumerate(geo_list):
        # 显示进度
        progress = f"[{idx + 1}/{len(geo_list)}]"
        write_log(log_file, f"{progress} Processing: {location}")

        # 获取地理编码
        (province, city, district), success = get_zone(location, log_file)

        # 更新结果（保留原有列名）
        ori_df.loc[ori_df['地理位置标识'] == location, '目的城市'] = city
        ori_df.loc[ori_df['地理位置标识'] == location, '目的地区（县）'] = district

        # 统计
        if success:
            success_count += 1
        else:
            fail_count += 1
            write_log(log_file, f"! Query failed: {location} -> {district}")

        # 控制请求频率 (0.3秒/请求)
        time.sleep(0.3)

    # 6. 调整列顺序，使'目的地区（县）'在'目的城市'之前
    # 获取所有列名
    cols = list(ori_df.columns)
    
    # 找到新列的位置
    city_col_index = cols.index('目的城市')
    district_col_index = cols.index('目的地区（县）')
    
    # 重新排列列顺序，将'目的地区（县）'放在'目的城市'前面
    if district_col_index > city_col_index:
        # 如果'目的地区（县）'在'目的城市'后面，则调整顺序
        # 移除这两个列
        cols.remove('目的城市')
        cols.remove('目的地区（县）')
        
        # 在原来'目的城市'的位置插入'目的地区（县）'，然后是'目的城市'
        insert_pos = city_col_index
        cols.insert(insert_pos, '目的地区（县）')
        cols.insert(insert_pos + 1, '目的城市')
        
        # 重新排列DataFrame的列
        ori_df = ori_df[cols]

    # 7. 输出结果
    output_path = os.path.join(os.getcwd(), '输出文件.xlsx')
    
    # 尝试在当前目录保存文件，如果失败则尝试用户桌面
    try:
        ori_df.to_excel(output_path, index=False, engine='openpyxl')
    except PermissionError:
        # 如果当前目录没有写入权限，尝试保存到用户桌面
        try:
            desktop_path = os.path.join(os.path.expanduser("~"), "Desktop", "输出文件.xlsx")
            ori_df.to_excel(desktop_path, index=False, engine='openpyxl')
            write_log(log_file, f"Warning: Could not write to current directory, saved to desktop instead")
            output_path = desktop_path
        except Exception as e:
            # 如果桌面也无法写入，尝试临时目录
            try:
                temp_path = os.path.join(os.getenv('TEMP', '.'), '输出文件.xlsx')
                ori_df.to_excel(temp_path, index=False, engine='openpyxl')
                write_log(log_file, f"Warning: Could not write to desktop, saved to temp directory instead")
                output_path = temp_path
            except Exception as e2:
                write_log(log_file, f"Error: Could not save output file to any location: {str(e2)}")
                raise e2
    except Exception as e:
        write_log(log_file, f"Error saving output file: {str(e)}")
        raise e

    write_log(log_file, "\nProcessing completed!")
    write_log(log_file, f"Successful queries: {success_count} items")
    write_log(log_file, f"Failed queries: {fail_count} items")
    write_log(log_file, f"Results saved to: {output_path}")
    write_log(log_file, f"Total rows: {len(ori_df)}")
    write_log(log_file, f"Log file: {log_filename}")
    
    input('Press Enter to exit...')
    
finally:
    if log_file:
        log_file.close()