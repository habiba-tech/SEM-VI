
# Read Data From Csv
import pandas as pd

df = pd.read_csv(
    "C:/Users/Dell/Documents/habiba/Data Science/prac2/student.csv",
    encoding="cp1252"
)

print("Our DataFrame")
print(df)


# Read the data 

import pandas as pd 

a = '[[["fruit", "Apple"], ["Size", "Large"], ["colour","Red"]]]'

data = pd.DataFrame(
    {key: val for key, val in eval(a)[0]},
    index=[0]
)

print(data)


# pre-processing

import pandas as pd 

df = pd.read_csv("titanic.csv")

print(df.to_string())

df.head(25)

df.dropna(inplace=True)
df.head(25)

df2 = df.fillna(value=0)
df2

df3 = df.fillna(value=5)
df3


# Manipulating 

import pandas as pd 
import numpy as np 

iris = pd.read_csv("Iris.csv")
print(iris['sepal_length'])
print(iris['sepal_length'] * 2)

print(iris['sepal_length'] == 2)
print(iris['species'] == 'sestosa')

groups = iris.groupby('species')
groups.get_group('setosa')


# filtering 

import pandas as pd 
d =  pd.read_csv("titanic.csv")
df = pd.DataFrame(d)
print(df)

df.loc[(df['Age']< 20) & (df['SibSp'] == 0)]
df.loc[df['Sex'].str.contains("fe")]


#sorting 
list =[4,10,1,7,5,8,12]
sorted(list)

sorted(list, reverse=Ture)

Tuple =((4,5),(10,12),(9,7))
sorted(Tuple)
