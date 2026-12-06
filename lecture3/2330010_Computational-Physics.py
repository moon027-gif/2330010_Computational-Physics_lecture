import os

os.chdir(os.path.abspath(os.path.dirname(__file__)))

import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import curve_fit
from scipy.integrate import trapezoid

# 데이터 읽어들이기 
bins, count = [], []
with open("hist2.csv", "r") as f:
    for line in f.readlines():
        _b, _c = [float(i) for i in line.split(",")]
        bins.append(_b)
        count.append(_c)

# 모델 함수 (단일 가우시안 함수)
# a: peak 높이, b: peak 위치, c: 그래프 폭
def particle(x, a, b, c):
    return a * np.exp(-((x - b)**2 / (2 * c**2)))

# 두 가우시안의 합 (입자 A + 입자 B)
# A와 B가 중간에서 서로 겹쳐져 있어 만약 A(또는 B)만 단독으로 피팅할 경우 B(또는 A)때문에 중간 영역의 빈도수가 높아져 실제 A(또는 B)의 결과 값보다 크게 측정되는 오류가 발생
# a1: A의 peak 높이, b1: A의 peak 위치, c1: A의 그래프 폭
# a2: B의 peak 높이, b2: B의 peak 위치, c2: B의 그래프 폭
def double_particle(x, a1, b1, c1, a2, b2, c2):
    return particle(x, a1, b1, c1) + particle(x, a2, b2, c2)

# curve_fit으로 최적의 파라미터 구하기
# p0: [a1, b1, c1, a2, b2, c2]의 초기 짐작값
fit_result = curve_fit(double_particle, bins, count, p0 = [1000, 1.0, 0.2, 500, 2.0, 0.5])
popt = fit_result[0] # Parameter OPTimization(최적 변수값), [a1, b1, c1, a2, b2, c2] 형식 

# 구해진 계수로 각 입자의 그래프(y값) 만들기
fit_A = particle(bins, popt[0], popt[1], popt[2])
fit_B = particle(bins, popt[3], popt[4], popt[5])

# trapezoid를 이용해 각각 적분하여 면적 구하기
area_A = trapezoid(fit_A, bins)
area_B = trapezoid(fit_B, bins)

# 두 입자의 생성비 출력
print("입자 A 적분값:", area_A)
print("입자 B 적분값:", area_B)
print("생성비 (A / B):", area_A / area_B)

# 그래프 그리기
plt.plot(bins, count, label="Data")
plt.plot(bins, fit_A, label="Particle A")
plt.plot(bins, fit_B, label="Particle B")
plt.legend()
plt.show()