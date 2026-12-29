import numpy as np

decades = np.arange(1980, 2030, 10)          # stop one step past 2020
print(decades)                               # [1980 1990 2000 2010 2020]

thresholds = np.linspace(200000, 600000, 5)  # 5 points, both ends
print(thresholds)                            # [200000. 300000. 400000. 500000. 600000.]
