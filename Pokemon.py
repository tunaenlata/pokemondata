import os
os.system ('cls')

import pandas as pd
pd.set_option('display.max_columns', None)

import matplotlib.pyplot as plt

# Cargar el conjunto de datos de Pokémon
url = 'https://gist.githubusercontent.com/armgilles/194bcff35001e7eb53a2a8b441e8b2c6/raw/92200bc0a673d5ce2110aaad4544ed6c4010f687/pokemon.csv'
pokemon_data = pd.read_csv(url)

# Mostrar las primeras filas del conjunto de datos
# print(pokemon_data.head())

# Mostrar la información del conjunto de datos
# print(pokemon_data.info())

# Mostrar la descripción estadística del conjunto de datos
# print(pokemon_data.describe())

"""
# Contar la cantidad de Pokémon por tipo
pokemon_por_tipo = pokemon_data['Type 1'].value_counts()
print(pokemon_por_tipo)
"""
"""
# Crear un gráfico de barras
plt.figure(figsize=(11, 6))
pokemon_por_tipo.plot(kind='bar', color='#66c2a5')
plt.title('Cantidad de Pokémon por Tipo', fontsize=14)
plt.xlabel('Tipo', fontsize=12)
plt.ylabel('Cantidad', fontsize=12)
plt.xticks(rotation=90)
plt.grid()
plt.show()
"""
"""
# Calcular el promedio de estadísticas por tipo
promedio_estadisticas = pokemon_data.groupby('Type 1')[['HP', 'Attack', 'Defense', 'Speed']].mean()
print(promedio_estadisticas)

# Crear un gráfico de barras apiladas
colors = ['#fc8d62', '#66c2a5', '#8da0cb', '#e78ac3']
promedio_estadisticas.plot(kind='bar', stacked=True, figsize=(11, 6), color=colors)
plt.title('Promedio de Estadísticas por Tipo de Pokémon', fontsize=14)
plt.xlabel('Tipo', fontsize=12)
plt.ylabel('Promedio de Estadísticas', fontsize=12)
plt.legend(title='Estadísticas', loc='upper left')
plt.grid()
plt.show()
"""
"""
# Crear un gráfico de dispersión de ataque vs defensa
plt.figure(figsize=(11, 6))
plt.scatter(pokemon_data['Attack'], pokemon_data['Defense'], color='#8da0cb', alpha=0.7, edgecolor='k', linewidth=0.5)
plt.title('Ataque vs Defensa de Pokémon', fontsize=14)
plt.xlabel('Ataque', fontsize=12)
plt.ylabel('Defensa', fontsize=12)
plt.grid()
plt.show()
"""

# Obtener los 10 Pokémon con mayor ataque
top_ataque = pokemon_data.nlargest(10, 'Attack')[['Name', 'Type 1', 'Attack', 'Defense', 'HP']]

# Mostrar la tabla
print(top_ataque)

# Obtener los 10 Pokémon con mayor defensa
top_defensa = pokemon_data.nlargest(10, 'Defense')[['Name', 'Type 1', 'Defense', 'Attack', 'HP']]

# Mostrar la tabla
print(top_defensa)