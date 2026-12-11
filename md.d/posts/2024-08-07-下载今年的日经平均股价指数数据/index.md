---
title: 下载今年的日经平均股价指数数据
date: '2024-08-07'
tags:
- Python
- code
- algorithm
- machine
- IP
- cat
- nc
- data
- machine-learning
- model
slug: download-nikkei-225-index-data-2023
---

异常检测（anomaly detection），即识别出与正常模式不一致的数据点，是数据科学中的一个重要任务。特别是在金融数据分析领域，异常检测可以识别出异常的市场行为，预测市场风险。

本周一（8 月 5 日），日经 225 指数大跌 12.4%，创下 1987 年以来最大单日跌幅。那有没有简单好用的 Python 代码库，能轻松标注出日经平均股价指数中的异常点呢？

![image-20240807130553271](img1.png)


PyCaret 就是这样一个傻瓜式的机器学习库，支持分类、回归、聚类、异常检测等多种机器学习任务。其中的异常检测模块提供了一些常用的异常检测算法。

仅需要如下所示的十几行代码，即可得到一个图表，其中红色的点表示被标注为异常的点，

![image-20240807130217930](img2.png)

```python
import yfinance as yf # pip install yfinance

from pycaret.anomaly import *

import matplotlib.pyplot as plt

  

# 下载今年的日经平均股价指数数据

nikkei = yf.download('^N225', start='2024-01-01', end='2024-08-06')

  

# 初始化 PyCaret 的异常检测模块

s = setup(nikkei)

  

# 创建模型，这里使用 Isolation Forest 异常检测算法

model = create_model('iforest')

  

# 标注异常点

anomalies = assign_model(model)

  

# 筛选出异常点

anomalies_only = anomalies[anomalies['Anomaly'] == 1]

  

# 绘制结果

plt.figure(figsize=(10, 6))

plt.plot(anomalies.index, anomalies['Close'], label='Nikkei 225 Close Price')

plt.scatter(anomalies_only.index, anomalies_only['Close'], color='red', label='Anomalies')

plt.xlabel('Date')

plt.ylabel('Close Price')

plt.title('Nikkei 225 Anomaly Detection')

plt.legend()

plt.show()

```
