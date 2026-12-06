import numpy as np
import matplotlib.pyplot as plt

year, nsports, sd, n1, n2 = np.loadtxt('C:/Users/moonh/OneDrive/바탕 화면/이화여자대학교/정규 학기/4학년 2학기/전산물리학/lecture3/SN_y_tot_V2.0.csv', \
                                       delimiter=';', unpack=True)

plt.plot(year, nsports)
plt.show()