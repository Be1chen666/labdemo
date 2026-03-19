"""
智能财务机器人 - Lab1 测试程序
验证开发环境是否配置成功
"""
import sys
import numpy as np
import pandas as pd
from sklearn.datasets import load_iris

#打印环境信息
print(f"Python版本: {sys.version}")
print(f"Numpy版本: {np.__version__}")
print(f"Pandas版本: {pd.__version__}")

#加载经典鸢尾花数据集
iris = load_iris()
df=pd.DataFrame(data=iris.data, columns=iris.feature_names)
df['species'] = iris.target
print('\n=====鸢尾花数据集统计摘要=====')
print(df.describe())
print(f"\n数据集形状: {df.shape}")
print(f"类别分布:\n{df['species'].value_counts()}")
print("\n环境配置成功，数据加载和基本分析正常运行！")
