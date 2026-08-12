import pandas as pd
import numpy as np 
import matplotlib as plt

iris = pd.read_csv('iris.csv')
#print(iris)
print(iris.head())
print(iris.shape[0])
print(iris.describe())
print(iris.info())