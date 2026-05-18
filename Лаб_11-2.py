import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('comptagevelo2017.csv')

print("Перші 5 рядків:")
print(df.iloc[:, [0] + list(range(2, 7))].head())
print("=" * 80)
print("\nІнформація про датафрейм:")
print(df.info())
print("=" * 80)
print("\nОписова статистика:")
print(df.describe())

total_all = df.iloc[:, 2:].sum().sum()
print("=" * 80)
print(f"\nЗагальна кількість велосипедистів за рік на всіх велодоріжках: {total_all}")

total_per_station = df.iloc[:, 2:].sum()
print("=" * 80)
print("\nЗагальна кількість велосипедистів за рік на кожній велодоріжці:")
print(total_per_station)

df['Date'] = pd.to_datetime(df['Date'], format='%d/%m/%Y')
df['Month'] = df['Date'].dt.month
df['Month_name'] = df['Date'].dt.month_name()  # Англійські назви місяців

ukrainian_months = {
    1: 'Січень', 2: 'Лютий', 3: 'Березень', 4: 'Квітень',
    5: 'Травень', 6: 'Червень', 7: 'Липень', 8: 'Серпень',
    9: 'Вересень', 10: 'Жовтень', 11: 'Листопад', 12: 'Грудень'
}
df['Month_ua'] = df['Month'].map(ukrainian_months)

print("=" * 80)
selected_stations = ['Berri1', 'Maisonneuve_2', 'Parc']
print("\nАналіз популярності по місяцях для обраних велодоріжок:")

for station in selected_stations:
    monthly = df.groupby('Month')[station].sum()
    max_month_num = monthly.idxmax()
    max_value = monthly.max()
    max_month_name = ukrainian_months[max_month_num]
    print(f"  {station}: найпопулярніший місяць - {max_month_name} (кількість: {max_value})")

station_for_plot = 'Berri1'
monthly_plot = df.groupby('Month')[station_for_plot].sum()

month_names = [ukrainian_months[i] for i in range(1, 13)]
plt.xticks(range(1, 13), month_names, rotation=45, ha='right')

plt.figure(figsize=(12, 6))
plt.plot(range(1, 13), monthly_plot.values, marker='o', linestyle='-', color='b', linewidth=2, markersize=8)
plt.title(f'Завантаженість велодоріжки {station_for_plot} по місяцях (2017)', fontsize=14, fontweight='bold')
plt.xlabel('Місяць', fontsize=12)
plt.ylabel('Кількість велосипедистів', fontsize=12)
plt.xticks(range(1, 13), month_names, rotation=45, ha='right')
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()
print("=" * 80)

print("\nДатафрейм з даними відвідування велодоріжок за 2017 рік (перші 5 рядків):")
df_display = df[['Date', 'Berri1', 'Boyer', 'Brébeuf', 'Maisonneuve_2', 'Parc', 'Rachel / Hôtel de Ville']].head()
print(df_display)