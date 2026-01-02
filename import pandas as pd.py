

import pandas as pd

cols = ['userId','movieId','rating','timestamp']
ratings = pd.read_csv('ratings.dat', sep='::', engine='python', names=cols)
print(ratings.head())

cols2 = ['userId','gender','age','occupation','zip']
users = pd.read_csv('users.dat', sep='::', engine='python', names=cols2)
print(users.head())

cols3 = ['movieId','title','genres']
movies = pd.read_csv('movies.dat', sep='::', engine='python', names=cols3)
print(movies.head())