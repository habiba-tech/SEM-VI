import pandas as pd 
from sklearn.preprocessing import StandardScaler, MinMaxScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline

data = {
    'Product' :[
        "Apple_Juice", "banana_Smoothie","Orange_jam",
        "Grape_jelly","Kiwi_parfait",",Mango_Chutney",
        "Pineapple_Sorbet","Strawberry_Yogurt",
        "Blurberry_pie","Cherry_Salsa"
    ],

'Category':[
    'Apple', "Banana","Orange","Grape","Kiwi",
    "Mango","Pineapple","Strawberry","Blueberry","Cherry"
],

"sales" :[1200 , 1700, 2200,1400, 2000, 1000, 1500, 1800,1300,1600],
"cost": [600, 850, 1100, 700,1000,500,750,900,650,800],
"profit":[600, 850, 1100, 700,1000,500,750,900,650,800]
}

# Create a DataFrame 
df = pd.DataFrame(data)

#Display the original datasets 
print("Original Datadet:")
print(df)

#Standardization and Normalization 
numeric_columns = ['sales','cost','profit']

scaler_standardization = StandardScaler()
scaler_normalization = MinMaxScaler()

#Standardization 
df_scaled_standardized = pd.DataFrame(
    scaler_standardization.fit_transform(df[numeric_columns]),
    columns = numeric_columns
)

#Normalization 
df_scaled_normalized = pd.DataFrame(
    scaler_normalization.fit_transform(df[numeric_columns]),
    columns = numeric_columns
)

#Combine scaled 
df_scaled = pd.concat(
    [
        df_scaled_standardized,
        df.drop(numeric_columns,axis=1)
    ],
    axis = 1
)

#Dispaly datasets 
print("\nDataset after Feature Scaling.")
print(df_scaled)


#step 2 : Feature Dummification 

#Identify Categorical columns
categorical_columns = ['Product','Category']

#Create a column transfomer for dummification
perprocessor = ColumnTransformer(
    transformers=[
        ('categorical', OneHotEncoder(), categorical_columns)
    ],
    remainder = 'passthrough'
)
#Apply the column transformer to the dataset 
df_dummified = pd.DataFrame(
    perprocessor.fit_transform(df)
)
#Dispaly datasets after feature dummification 
print("\nDataset after Feature Dummification ")
print(df_dummified)
