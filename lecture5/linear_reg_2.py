import numpy as np
from matplotlib import pyplot as plt

print(np.pi)

# true data
N = 100

# reshape = 기존 데이터는 유지하고 차원과 형상을 바꿈.
# ex) 3개의 행과 4개의 열로 구성된 배열로 재설정하고 싶으면 reshape(3, 4)
# reshape(N, 1) = N개 행, 1개 열
X = np.linspace(0, 2 * np.pi, N).reshape(N, 1)
print(X[:5])

# plot 그리기
y = np.sin(X)
plt.plot(X, y)
plt.scatter(X, y)
plt.show()

# 랜덤 노이즈 만들어주기
np.random.seed(1)
y += 0.3*np.random.randn(N, 1)

plt.scatter(X, y)
plt.title('sine wave noise data')
plt.show()

# 기존 그래프와 함께 plotting

y = np.sin(X)
plt.plot(X, y)

# add noise
np.random.seed(1)
y += 0.3*np.random.randn(N, 1)

plt.scatter(X, y)
plt.title('sine wave data')
plt.show()


# shuffle data
np.random.seed(10)

# N은 100이므로 0~90까지의 수를 섞어준다
idx = np.random.permutation(N)
print(idx)

suffle_X = X[idx]
suffle_y = y[idx]

print(suffle_X[:3])
print(suffle_y[:3])

# 3:1 의 비율로 train test를 나눔
n = int(N * (3/4))

# train data
X_train = suffle_X[:n]
y_train = suffle_y[:n]

# test data
X_test = suffle_X[n:]
y_test = suffle_y[n:]

# plot
plt.scatter(X_train, y_train, label='train')
plt.legend()
plt.title('sine wave train data')
plt.show()

plt.scatter(X_test, y_test, label='test')
plt.legend()
plt.title('sine wave test data')
plt.show()

from sklearn.linear_model import LinearRegression

reg = LinearRegression()
reg.fit(X_train, y_train)

print('w0: ', reg.intercept_)
print('w1: ', reg.coef_)

Pred = reg.predict(X_train)

plt.figure()
plt.scatter(X_train, Pred, label='pred')
plt.scatter(X_train, y_train, label='target')
plt.legend()
plt.title('train data')
plt.show()

plt.figure()
plt.scatter(X_test, reg.predict(X_test), label='pred')
plt.scatter(X_test, y_test, label='target')
plt.legend()
plt.title('test data')
plt.show()