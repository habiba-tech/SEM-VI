
import pandas as pd
from sklearn.preprocessing import StandardScaler, MinMaxScaler

data = {
    'Product': ['Apple','Banana','Orange','Grape','Mango'],
    'Category': ['Fruit','Fruit','Fruit','Fruit','Fruit'],
    'sales': [1200,1700,2200,1400,2000],
    'cost': [600,850,1100,700,1000],
    'profit': [600,850,1100,700,1000]
}

df = pd.DataFrame(data)
print("Original Dataset:\n", df)

cols = ['sales','cost','profit']

# Standardization
df[cols] = StandardScaler().fit_transform(df[cols])
print("\nStandardization:\n", df)

# Normalization
df[cols] = MinMaxScaler().fit_transform(df[cols])
print("\nNormalization:\n", df)

# Dummification
df_dummy = pd.get_dummies(df, columns=['Product','Category'])
print("\nDummification:\n", df_dummy)
