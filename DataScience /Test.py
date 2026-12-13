
import pandas as pd
from sklearn.preprocessing import StandardScaler, MinMaxScaler, OneHotEncoder

data = {
    'Product': ['Apple_Juice','Banana_Smoothie','Orange_Jam','Grape_Jelly','Kiwi_Parfait','Mango_Chutney','Pineapple_Sorbet','Strawberry_Yogurt','Blueberry_Pie','Cherry_Salsa'],
    'Category': ['Apple','Banana','Orange','Grape','Kiwi','Mango','Pineapple','Strawberry','Blueberry','Cherry'],
    'sales': [1200,1700,2200,1400,2000,1000,1500,1800,1300,1600],
    'cost': [600,850,1100,700,1000,500,750,900,650,800],
    'profit': [600,850,1100,700,1000,500,750,900,650,800]
}

df = pd.DataFrame(data)
print("Original Dataset:\n", df)

# Feature Scaling
cols = ['sales','cost','profit']
df[cols] = StandardScaler().fit_transform(df[cols])

print("\nAfter Feature Scaling:\n", df)

# Feature Dummification
df_dummy = pd.get_dummies(df, columns=['Product','Category'])

print("\nAfter Feature Dummification:\n", df_dummy)
