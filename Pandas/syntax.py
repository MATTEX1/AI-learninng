import pandas as pd

persons = {
    "name": ["Koorosh", "Majid"],
    "age": [14, 16],
    "city": ["Tehran", "Esfehan"]
}

persons_df = pd.DataFrame(persons)

print(persons_df)
print()
print(persons_df.index)
print(list(persons_df.index))
print(persons_df.columns)
print(list(persons_df.columns))
print(len(persons_df))
# len --> number of row

print('*'*80)
df = pd.read_csv("Iris2.csv",
 names=["sepal_length", "sepal_width", "petal_length", "petal_width", "label"])
print(df)