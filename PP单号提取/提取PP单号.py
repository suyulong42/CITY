import pandas as pd
import re
import os
from openpyxl import load_workbook
from openpyxl.utils.dataframe import dataframe_to_rows

def extract_pp_numbers_from_excel():
    # 检查文件是否存在
    file_path = '提取PP单号.xlsx'
    if not os.path.exists(file_path):
        print(f"错误：找不到文件 {file_path}")
        return
    
    try:
        # 使用openpyxl加载工作簿以保持原有格式
        workbook = load_workbook(file_path)
        worksheet = workbook.active
        
        # 读取Excel文件用于数据处理
        df = pd.read_excel(file_path)
        
        # 如果DataFrame为空
        if df.empty:
            print("错误：Excel文件为空")
            return
        
        # 创建一个函数来提取PP单号
        def extract_pp_numbers(text):
            if pd.isna(text):
                return ''
            # 使用正则表达式查找所有以PP开头的单号
            pp_numbers = re.findall(r'PP\d+', str(text))
            # 用/连接所有找到的单号
            return '/'.join(pp_numbers)
        
        # 对A列的每一行应用提取函数
        # 假设第一列是A列
        processed_data = df.iloc[:, 0].apply(extract_pp_numbers)
        
        # 将处理后的数据写入B列，保持原有格式
        for i, value in enumerate(processed_data, start=2):  # 从第2行开始，第1行是标题
            worksheet[f'B{i}'] = value
        
        # 设置B列标题
        worksheet['B1'] = '处理后'
        
        # 保存工作簿，保持原有格式
        workbook.save(file_path)
        
        print("处理完成！PP单号已提取到B列。")
        
        # 显示前几行结果作为示例
        print("\n处理结果示例：")
        for i in range(min(5, len(processed_data))):
            print(f"第{i+2}行: {processed_data.iloc[i]}")
        
    except Exception as e:
        print(f"处理文件时出错：{str(e)}")

if __name__ == "__main__":
    extract_pp_numbers_from_excel()