import os
os.chdir(os.path.abspath(os.path.dirname(__file__)))

import numpy as np
import matplotlib.pyplot as plt
x = []
y = []

with open("input.csv", "r") as f:
    for line in f,readlines():
        _x, _y = [float(i) for i in line.split(" ")]
        x.append(_x)
        y.append(_y)
coefficients = np.polyfit(x, y, 2) # 2는 다항식의 차수를 의미 (2차 다항식)
poly_eq = np.poly1d(coefficients)  # 다항식을 생성

# 피팅된 함수에 따라 y 값을 계산
y_fit = poly_eq(x)

# 원래 데이터와 피팅된 함수를 그래프로 표현
plt.scatter(x, y, label='Original Data', color='blue') # 원본 데이터 (산점도)
plt.plot(x, y_fit, label='Fitted Polynomial', color='red') # 피팅된 다항식

# 그래프 꾸미기
plt.xlabel('x')
plt.ylabel('y')
plt.legend()
plt.title(f'Polynomial Fit (Degree: 2)\nEquation: {coefficients[0]:.2f}x^2 + {coefficients[1]:.2f}x + {coefficients[2]:.2f}')
plt.grid(True)

# 그래프 출력
plt.show()