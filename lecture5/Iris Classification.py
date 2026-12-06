from sklearn import datasets

iris = datasets.load_iris()

import matplotlib.pyplot as plt

fig, ax = plt.subplots()
scatter = ax.scatter(iris.data[:, 0], iris.data[:, 2], c=iris.target)
ax.set(xlabel=iris.feature_names[0], ylabel=iris.feature_names[2])
ax.legend(
    scatter.legend_elements()[0],
    iris.target_names,
    loc="lower right",
    title="clases"
)

plt.show()

# 붓꽃 데이터셋 로드
iris = datasets.load_iris()

# 데이터 전체 출력
print("Iris Dataset Overview\n")
print("Keys:", iris.keys(), "\n")

print("Decription:\n", iris['DESCR'][:2000], "\n...") # 설명이 길어 일부만 출력
print("\nFeature Names:\n", iris['feature_names'], "\n")
print("target Names:\n", iris['target_names'], "\n")

print("Data (features):\n", iris['data'], "\n")
print("Target (class labels):\n", iris['target'])

import os
os.chdir(os.path.abspath(os.path.dirname(__file__)))

import pandas as pd
from sklearn.datasets import load_iris

iris = load_iris()

iris_df = pd.DataFrame(data=iris['data'], columns=iris['feature_names'])
iris_df['target'] = iris['target']

iris_df.to_csv("iris_cataset.csv", index=False) # 현재 작업 디텍토리에 저장