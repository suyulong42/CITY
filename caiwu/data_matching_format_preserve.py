import pandas as pd
from openpyxl import load_workbook

def match_data_preserve_format():
    # 文件路径
    supply_chain_file = "供应链账户2024.xlsx"
    ledger_file = "明细账回单2024.xlsx"
    output_file = "明细账回单2024_更新.xlsx"
    
    try:
        print("正在读取数据...")
        
        # 读取供应链账户数据 (D列日期, E列银行导出名单, I列贷方)
        supply_chain_df = pd.read_excel(supply_chain_file, usecols=[3, 4, 8])
        supply_chain_df.columns = ["日期", "银行导出名单", "贷方"]
        # 删除空行
        supply_chain_df = supply_chain_df.dropna(subset=["日期", "贷方"]).reset_index(drop=True)
        
        print(f"供应链账户有效数据行数: {len(supply_chain_df)}")
        
        # 创建查找字典：(日期, 贷方) -> 银行导出名单
        supply_chain_dict = {}
        for index, row in supply_chain_df.iterrows():
            date = row["日期"]
            credit = row["贷方"]
            bank_name = row["银行导出名单"]
            key = (date, credit)
            supply_chain_dict[key] = bank_name
        
        print(f"创建了 {len(supply_chain_dict)} 个唯一键值对")
        
        # 使用openpyxl加载明细账回单文件以保持格式
        print("正在加载明细账回单文件...")
        wb = load_workbook(ledger_file)
        ws = wb.active
        
        # 遍历明细账回单数据，从第3行开始 (索引3)
        matched_count = 0
        row_index = 3  # 从第3行开始
        
        # 获取最大行数
        max_row = ws.max_row
        
        print(f"明细账回单数据行数: {max_row}")
        
        while row_index <= max_row:
            # 读取A列(日期)和G列(贷方)
            date_cell = ws.cell(row=row_index, column=1)  # A列
            credit_cell = ws.cell(row=row_index, column=7)  # G列
            
            date = date_cell.value
            credit = credit_cell.value
            
            # 查找匹配项
            key = (date, credit)
            if key in supply_chain_dict:
                # 找到匹配项，更新K列
                bank_name = supply_chain_dict[key]
                ws.cell(row=row_index, column=11).value = bank_name  # K列
                matched_count += 1
                print(f"匹配成功: 日期={date}, 贷方={credit}, 银行导出名单={bank_name}")
            
            row_index += 1
        
        # 保存更新后的数据到新文件
        wb.save(output_file)
        print(f"\n匹配完成! 共匹配 {matched_count} 条记录")
        print(f"结果已保存到: {output_file}，原始格式已保持")
        
    except FileNotFoundError as e:
        print(f"文件未找到: {e}")
    except Exception as e:
        print(f"处理过程中出现错误: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    match_data_preserve_format()