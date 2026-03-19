import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

def generate_financial_data(num_records=100):
    """
    生成虚拟财务数据
    
    参数:
    num_records: 要生成的数据记录数量，默认为100
    
    返回:
    包含财务数据的DataFrame
    """
    # 定义公司名称列表
    companies = [
        "创新科技有限公司", "未来制造集团", "智慧服务股份", "绿色能源公司", "数字金融集团",
        "智能制造有限公司", "云端技术公司", "生物制药集团", "新能源科技", "互联网服务公司",
        "智能物流集团", "环保材料公司", "健康医疗集团", "教育培训公司", "房地产投资集团"
    ]
    
    # 初始化数据字典
    data = {
        "日期": [],
        "公司名称": [],
        "营业收入": [],
        "营业成本": [],
        "净利润": [],
        "总资产": [],
        "总负债": []
    }
    
    # 获取当前日期前一年的日期范围
    start_date = datetime.now() - timedelta(days=365)
    
    # 生成指定数量的财务数据记录
    for _ in range(num_records):
        # 随机选择公司
        company = random.choice(companies)
        
        # 生成随机日期
        random_days = random.randint(0, 365)
        date = start_date + timedelta(days=random_days)
        
        # 生成合理的财务数据（单位：万元）
        revenue = round(random.uniform(1000, 100000), 2)  # 营业收入：100万-10亿
        cost_ratio = random.uniform(0.5, 0.8)  # 成本占收入比例
        cost_of_goods_sold = round(revenue * cost_ratio, 2)  # 营业成本
        
        # 净利润通常为收入的5%-20%
        net_profit_margin = random.uniform(0.05, 0.20)
        net_profit = round(revenue * net_profit_margin, 2)
        
        # 总资产：通常是收入的1-3倍
        total_assets = round(revenue * random.uniform(1.0, 3.0), 2)
        
        # 总负债：通常是总资产的20%-70%
        debt_ratio = random.uniform(0.2, 0.7)
        total_liabilities = round(total_assets * debt_ratio, 2)
        
        # 添加到数据字典
        data["日期"].append(date.strftime("%Y-%m-%d"))
        data["公司名称"].append(company)
        data["营业收入"].append(revenue)
        data["营业成本"].append(cost_of_goods_sold)
        data["净利润"].append(net_profit)
        data["总资产"].append(total_assets)
        data["总负债"].append(total_liabilities)
    
    # 创建DataFrame
    df = pd.DataFrame(data)
    return df

def save_to_csv(df, filename="financial_data.csv"):
    """
    将财务数据保存为CSV文件
    
    参数:
    df: 包含财务数据的DataFrame
    filename: 输出文件名
    """
    df.to_csv(filename, index=False, encoding='utf-8-sig')
    print(f"财务数据已保存至 {filename}")

if __name__ == "__main__":
    # 生成100条虚拟财务数据
    financial_df = generate_financial_data(100)
    
    # 保存为CSV文件
    save_to_csv(financial_df, "financial_data.csv")
    
    print("成功生成包含100条虚拟财务数据的CSV文件！")
    print("\n数据预览:")
    print(financial_df.head())