import pandas as pd
import numpy as np
from matplotlib import pyplot as plt
from sklearn.cluster import KMeans
from sklearn.preprocessing import MinMaxScaler


df = pd.read_csv("test.csv")

x = pd.DataFrame(df.iloc[:,[4,7]].values)

# np.random.seed(200000)
k=3

#centroids[i] = [x,y]

centroids = {
    i+1:[np.random.randint(0,2),np.random.randint(0,2)]
    for i in range(k)
    }

fig = plt.figure(figsize=(10,2))
plt.scatter(x[0],x[1],color='k')
colmap = {1:'r',2:'g',3:'b'}
for i in centroids.keys():
    plt.scatter(*centroids[i],color=colmap[i])

plt.xlim(-2,3)
plt.ylim(-2,10)
plt.show()
            


