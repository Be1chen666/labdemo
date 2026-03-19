# 财务数据分析工具

这是一个基于Python的财务数据分析工具，可以生成虚拟财务数据并进行深入分析。

## 功能特性

1. 生成包含100条虚拟财务数据的CSV文件
   - 字段包括：日期、公司名称、营业收入、营业成本、净利润、总资产、总负债

2. 数据分析功能：
   - 读取CSV数据
   - 计算每家公司的毛利率、净利率、资产负债率
   - 按净利率排名，找出TOP5公司
   - 绘制TOP5公司的财务指标对比柱状图
   - 将分析结果保存为Excel文件

## 依赖库

- pandas: 数据处理
- matplotlib: 数据可视化
- openpyxl: Excel文件操作
- numpy: 数值计算

## 文件结构

- `main.py`: 主程序入口
- `data_generator.py`: 生成虚拟财务数据
- `analyzer.py`: 财务数据分析核心功能
- `requirements.txt`: 项目依赖
- `financial_data.csv`: 生成的财务数据文件
- `top5_comparison.png`: TOP5公司财务指标对比图
- `financial_analysis_results_*.xlsx`: Excel分析报告

## 使用方法

### 方法一：直接运行主程序
```bash
python main.py
```

### 方法二：分别运行各模块
1. 生成数据
```bash
python data_generator.py
```

2. 运行分析
```bash
python analyzer.py
```

## 输出文件

- `financial_data.csv`: 包含100条财务数据的CSV文件
- `top5_comparison.png`: TOP5公司财务指标对比柱状图
- `financial_analysis_results_*.xlsx`: Excel格式的详细分析报告，包含：
  - 原始数据表
  - TOP公司分析表
  - 公司汇总统计表

## 分析指标说明

- **毛利率** = (营业收入 - 营业成本) / 营业收入 × 100%
- **净利率** = 净利润 / 营业收入 × 100%
- **资产负债率** = 总负债 / 总资产 × 100%