#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
财务数据分析工具主程序
该程序可以生成虚拟财务数据并进行分析
"""

import os
import sys
from data_generator import generate_financial_data, save_to_csv
from analyzer import FinancialDataAnalyzer

def main():
    """
    主函数：执行完整的财务数据分析流程
    """
    print("="*60)
    print("财务数据分析工具")
    print("="*60)
    
    # 检查是否存在财务数据文件，如果不存在则生成
    data_file = "financial_data.csv"
    
    if not os.path.exists(data_file):
        print(f"未找到数据文件 {data_file}，正在生成虚拟财务数据...")
        
        # 生成100条虚拟财务数据
        financial_df = generate_financial_data(100)
        
        # 保存为CSV文件
        save_to_csv(financial_df, data_file)
        
        print("虚拟财务数据生成完成！")
    else:
        print(f"检测到数据文件 {data_file}，直接进行分析...")
    
    print()
    
    # 创建财务数据分析器实例
    analyzer = FinancialDataAnalyzer(data_file)
    
    # 运行完整的财务数据分析
    success = analyzer.run_full_analysis(top_n=5)
    
    if success:
        print("\n所有分析任务已完成！")
        print("- 生成了包含100条财务数据的CSV文件")
        print("- 计算了毛利率、净利率、资产负债率")
        print("- 找出了净利率TOP5公司")
        print("- 绘制了财务指标对比柱状图")
        print("- 保存了完整的Excel分析报告")
    else:
        print("\n分析过程中出现错误，请检查数据文件和程序日志。")

if __name__ == "__main__":
    main()