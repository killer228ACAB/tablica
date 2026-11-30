

import pandas as pd
df = pd.read_csv('C:/Users/Student/Documents/руп 11 жуковин/таблица фильма.csv', sep=';', encoding='cp1251')
print('$$$$$$$$$$$$     загруженная база данных     $$$$$$$$$$$$')
print(df)

print("$$$$$$$$$$$$     сортировка по дате выхода        $$$$$$$$$$$$")
df_sorted_data_asc = df.sort_values(by='год выхода', ascending=True)
print(df_sorted_data_asc)
print("\n")

print("$$$$$$$$$$$$     сортировка по названию      $$$$$$$$$$$$")
df_sorted_data_asc = df.sort_values(by='название', ascending=True)
print(df_sorted_data_asc)
print("\n")


print("$$$$$$$$$$$$     сортировка по рейтингу      $$$$$$$$$$$$")
df_sorted_data_asc = df.sort_values(by='Рейтинг', ascending=True)
print(df_sorted_data_asc)
print("\n")

print("$$$$$$$$$$$$     сортировка по главным героям     $$$$$$$$$$$$")
df_sorted_data_asc = df.sort_values(by='главный герой', ascending=True)
print(df_sorted_data_asc)
print("\n")
