import pandas as pd

def match_data():
    # 读取供应链账户文件
    supply_chain_file = "供应链账户2024.xlsx"
    # 读取明细账回单文件
    ledger_file = "明细账回单2024.xlsx"
    # 输出文件名
    output_file = "明细账回单2024_更新.xlsx"
    
    try:
        # 先读取查看供应链账户文件的列结构
        supply_chain_full = pd.read_excel(supply_chain_file)
        print("供应链账户文件的列名:")
        print(supply_chain_full.columns.tolist())
        print("供应链账户前几行数据:")
        print(supply_chain_full.head())
        
        # 读取明细账回单文件的列结构
        ledger_full = pd.read_excel(ledger_file)
        print("\n明细账回单文件的列名:")
        print(ledger_full.columns.tolist())
        print("明细账回单前几行数据:")
        print(ledger_full.head())
        
        # 根据实际列索引读取数据
        # 供应链账户: D列(索引3)从第2行开始, E列(索引4), I列(索引8)
        supply_chain_df = pd.read_excel(supply_chain_file, usecols=[3, 4, 8])
        supply_chain_df.columns = ["日期", "银行导出名单", "贷方"]
        # 删除空行
        supply_chain_df = supply_chain_df.dropna(subset=["日期", "贷方"]).reset_index(drop=True)
        
        # 明细账回单: A列(索引0)从第3行开始, G列(索引6), K列(索引10)
        ledger_original_df = pd.read_excel(ledger_file)
        
        print(f"\n供应链账户有效数据行数: {len(supply_chain_df)}")
        print(f"明细账回单数据行数: {len(ledger_original_df)}")
        
        # 创建一个字典用于快速查找：(日期, 贷方) -> 银行导出名单
        supply_chain_dict = {}
        for index, row in supply_chain_df.iterrows():
            # 处理日期格式，确保可以正确比较
            date = row["日期"]
            credit = row["贷方"]
            bank_name = row["银行导出名单"]
            
            # 使用元组作为键
            key = (date, credit)
            supply_chain_dict[key] = bank_name
        
        print(f"创建了 {len(supply_chain_dict)} 个唯一键值对")
        
        # 遍历明细账回单数据，从第3行开始 (索引2)
        matched_count = 0
        for index in range(2, len(ledger_original_df)):
            if index < len(ledger_original_df):
                date = ledger_original_df.iloc[index, 0]  # A列
                credit = ledger_original_df.iloc[index, 6]  # G列
                
                # 查找匹配项
                key = (date, credit)
                if key in supply_chain_dict:
                    # 找到匹配项，更新K列 (索引10)
                    bank_name = supply_chain_dict[key]
                    ledger_original_df.iloc[index, 10] = bank_name  # K列
                    matched_count += 1
                    print(f"匹配成功: 日期={date}, 贷方={credit}, 银行导出名单={bank_name}")
        
        # 保存更新后的数据到新文件
        ledger_original_df.to_excel(output_file, index=False)
        print(f"\n匹配完成! 共匹配 {matched_count} 条记录")
        print(f"结果已保存到: {output_file}")
        
    except FileNotFoundError as e:
        print(f"文件未找到: {e}")
    except Exception as e:
        print(f"处理过程中出现错误: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    match_data()