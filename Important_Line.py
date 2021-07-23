import pandas as pd
import random as rd
import numpy as np

# ## Pandas data frame changing entire column by another  
# X_train = pd.DataFrame(data.iloc[:,3].values)

# min_max_scaler = preprocessing.MinMaxScaler()
# X_train_minmax = min_max_scaler.fit_transform(X_train)


data1 = data.assign(minmax = X_train_minmax )

data1['ALIGN'] = data1['minmax']

# #randomly changing value from column (str to int )

C_dat=pd.DataFrame(final_data)

encoder= ce.OrdinalEncoder(cols=['ALIGN'],return_df=True,mapping=[
    {'col':'ALIGN','mapping':{'Good Characters':0,'Neutral Characters':1,
                              'Bad Characters':2}}])

# ##Original data
# C_dat

## fit and transform train data 

C_dat_transformed = encoder.fit_transform(C_dat)







