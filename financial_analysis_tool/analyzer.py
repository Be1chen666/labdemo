import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from datetime import datetime
import os

# 设置中文字体支持
plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei']  # 用来正常显示中文标签
plt.rcParams['axes.unicode_minus'] = False  # 用来正常显示负号

class FinancialDataAnalyzer:
    """
    财务数据分析器类
    提供读取、计算、分析和可视化财务数据的功能
    """
    
    def __init__(self, csv_file_path):
        """
        初始化财务数据分析器
        
        参数:
        csv_file_path: CSV文件路径
        """
        self.csv_file_path = csv_file_path
        self.df = None
        self.analysis_results = None
        
    def load_data(self):
        """
        读取CSV数据文件
        """
        try:
            self.df = pd.read_csv(self.csv_file_path, encoding='utf-8-sig')
            print(f"成功读取数据文件，共 {len(self.df)} 条记录")
            return True
        except FileNotFoundError:
            print(f"错误：找不到文件 {self.csv_file_path}")
            return False
        except Exception as e:
            print(f"读取文件时发生错误: {str(e)}")
            return False
    
    def calculate_ratios(self):
        """
        计算财务比率指标
        包括毛利率、净利率、资产负债率
        """
        if self.df is None:
            print("错误：请先加载数据")
            return False
            
        # 计算毛利率 = (营业收入 - 营业成本) / 营业收入
        self.df['毛利率'] = round(
            (self.df['营业收入'] - self.df['营业成本']) / self.df['营业收入'] * 100, 2
        )
        
        # 计算净利率 = 净利润 / 营业收入
        self.df['净利率'] = round(
            self.df['净利润'] / self.df['营业收入'] * 100, 2
        )
        
        # 计算资产负债率 = 总负债 / 总资产
        self.df['资产负债率'] = round(
            self.df['总负债'] / self.df['总资产'] * 100, 2
        )
        
        print("财务比率指标计算完成")
        return True
    
    def get_top_companies_by_net_margin(self, top_n=5):
        """
        获取按净利率排名的前N家公司
        
        参数:
        top_n: 返回前N家公司的数量，默认为5
        
        返回:
        按净利率排序的前N家公司DataFrame
        """
        if '净利率' not in self.df.columns:
            print("错误：请先计算财务比率")
            return None
            
        # 按净利率降序排列，并获取前N家公司
        top_companies = (
            self.df.groupby('公司名称')[['净利率', '毛利率', '资产负债率', '营业收入', '净利润']]
            .mean()
            .sort_values(by='净利率', ascending=False)
            .head(top_n)
        )
        
        print(f"已获取净利率排名前{top_n}的公司")
        return top_companies
    
    def plot_top_companies_comparison(self, top_companies_df, output_file="top5_comparison.png"):
        """
        绘制TOP5公司财务指标对比柱状图
        
        参数:
        top_companies_df: TOP5公司数据
        output_file: 输出图片文件名
        """
        if top_companies_df is None:
            print("错误：没有有效的TOP公司数据")
            return False
            
        # 创建图表
        fig, ax = plt.subplots(figsize=(12, 8))
        
        # 准备数据
        companies = top_companies_df.index.tolist()
        gross_margin = top_companies_df['毛利率'].values
        net_margin = top_companies_df['净利率'].values
        debt_asset_ratio = top_companies_df['资产负债率'].values
        
        # 设置柱状图的x轴位置
        x = np.arange(len(companies))
        width = 0.25  # 柱子宽度
        
        # 绘制三个指标的柱状图
        bars1 = ax.bar(x - width, gross_margin, width, label='毛利率(%)', alpha=0.8)
        bars2 = ax.bar(x, net_margin, width, label='净利率(%)', alpha=0.8)
        bars3 = ax.bar(x + width, debt_asset_ratio, width, label='资产负债率(%)', alpha=0.8)
        
        # 设置图表标题和标签
        ax.set_xlabel('公司名称')
        ax.set_ylabel('百分比 (%)')
        ax.set_title('TOP5公司财务指标对比分析', fontsize=16, fontweight='bold')
        ax.set_xticks(x)
        ax.set_xticklabels(companies, rotation=45, ha='right')
        ax.legend()
        
        # 在柱子上添加数值标签
        def add_value_labels(bars):
            for bar in bars:
                height = bar.get_height()
                ax.annotate(f'{height:.2f}%',
                           xy=(bar.get_x() + bar.get_width() / 2, height),
                           xytext=(0, 3),  # 3 points vertical offset
                           textcoords="offset points",
                           ha='center', va='bottom', fontsize=9)
        
        add_value_labels(bars1)
        add_value_labels(bars2)
        add_value_labels(bars3)
        
        # 调整布局以防止标签被截断
        plt.tight_layout()
        
        # 保存图片
        plt.savefig(output_file, dpi=300, bbox_inches='tight')
        print(f"财务指标对比图已保存至 {output_file}")
        
        # 显示图表
        plt.show()
        
        return True
    
    def save_analysis_to_excel(self, top_companies_df, excel_filename=None):
        """
        将分析结果保存为Excel文件
        
        参数:
        top_companies_df: TOP5公司数据
        excel_filename: Excel输出文件名
        """
        if excel_filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            excel_filename = f"financial_analysis_results_{timestamp}.xlsx"
            
        with pd.ExcelWriter(excel_filename, engine='openpyxl') as writer:
            # 原始数据
            self.df.to_excel(writer, sheet_name='原始数据', index=False)
            
            # TOP公司数据
            top_companies_df.to_excel(writer, sheet_name='TOP公司分析')
            
            # 按公司汇总的完整数据
            summary_df = (
                self.df.groupby('公司名称')[['营业收入', '营业成本', '净利润', '总资产', '总负债', '毛利率', '净利率', '资产负债率']]
                .agg({
                    '营业收入': ['sum', 'mean'],
                    '营业成本': ['sum', 'mean'],
                    '净利润': ['sum', 'mean'],
                    '总资产': ['mean'],
                    '总负债': ['mean'],
                    '毛利率': 'mean',
                    '净利率': 'mean',
                    '资产负债率': 'mean'
                })
                .round(2)
            )
            summary_df.to_excel(writer, sheet_name='公司汇总统计')
            
        print(f"分析结果已保存至 {excel_filename}")
        return excel_filename
    
    def run_full_analysis(self, top_n=5):
        """
        运行完整的财务数据分析流程
        
        参数:
        top_n: TOP公司数量，默认为5
        """
        print("="*50)
        print("开始财务数据分析...")
        print("="*50)
        
        # 1. 加载数据
        if not self.load_data():
            return False
        
        # 2. 计算财务比率
        if not self.calculate_ratios():
            return False
        
        # 3. 获取TOP公司
        top_companies = self.get_top_companies_by_net_margin(top_n)
        if top_companies is None:
            return False
        
        print("\n净利率排名前{}公司:".format(top_n))
        print(top_companies)
        
        # 4. 绘制对比图
        self.plot_top_companies_comparison(top_companies)
        
        # 5. 保存分析结果到Excel
        excel_file = self.save_analysis_to_excel(top_companies)
        
        print("\n财务数据分析完成！")
        print(f"- 分析结果已保存至: {excel_file}")
        print(f"- 对比图表已保存至: top5_comparison.png")
        
        return True

if __name__ == "__main__":
    # 创建财务数据分析器实例
    analyzer = FinancialDataAnalyzer("financial_data.csv")
    
    # 运行完整的财务数据分析
    analyzer.run_full_analysis(top_n=5)