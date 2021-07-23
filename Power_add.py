import pandas as pd
import random as rd
import numpy as np

data_M = pd.read_csv('Data_Set/marvel.csv')
data_D = pd.read_csv('Data_Set/dc.csv')

lt_M = []
lt_D = []

## Characters
for i in range(len(data_M)):  # to find nan 
    s = np.random.randint(1,10)
    lt_M.append(s)

data_M["Power"]= lt_M

data_M.to_csv("Marvel_Data.csv")

for i in range(len(data_D)):  # to find nan 
    s = np.random.randint(1,10)
    lt_D.append(s)    
    
data_D["Power"]= lt_D   

data_D.to_csv("DC_Data.csv")
    



