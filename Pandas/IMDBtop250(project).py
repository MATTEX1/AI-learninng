import pandas as pd

df = pd.read_csv('IMDBTop250.csv')
df1 = df.set_index('name')

Interstellar = df1.loc['Interstellar']
wall_e = df1.loc['WALL·E']
godfather = df1.loc['The Godfather']

df2 = pd.DataFrame([Interstellar, wall_e, godfather])
df2 = df2[['rank', 'year', 'rating', 'genre']]
print(df2)
max_rating = df2['rating'].idxmax()
print(max_rating)

lastest_film = df2['year'].idxmax()
print(lastest_film)

adventure_movie = []

for movie in 'Interstellar', 'WALL·E', 'The Godfather':
    if 'Adventure' in df2.loc[movie]['genre']:
        adventure_movie.append(movie)
print(adventure_movie)
