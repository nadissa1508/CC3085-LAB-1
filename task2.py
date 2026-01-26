# Universidad del Valle de Guatemala
# Curso: CC3085 - Inteligencia Artificial
# Task 2 – Ingeniería de Datos

import numpy as np
import pandas as pd

# ----------| Generación de Dataset Sucio |----------

# Crear el DataFrame
np.random.seed(88)  # Para reproducibilidad

edades = np.random.randint(18, 65, size=100)
salarios = np.random.randint(3000, 15000, size=100)

# Crear el desbalance de clases en Compró_Producto: 90 ceros y 10 unos
compras = np.array([0]*90 + [1]*10)
np.random.shuffle(compras)

df = pd.DataFrame({
    "Edad": edades,
    "Salario": salarios,
    "Compró_Producto": compras
})

# Introducir NaN en el 10% de la columna Edad
indices_nan = np.random.choice(df.index, size=10, replace=False)

for i in indices_nan:
    df.loc[i, "Edad"] = np.nan

print("\n---------- Paso 1 (Resultados): Generación de Dataset Sucio ----------\n\n" + str(df))
print("\n----- Total de valores nulos -----\n\n" + str(df.isna().sum()))
print("\n----- Distribución de clases en 'Compró_Producto' -----\n\n" 
    + str(df['Compró_Producto'].value_counts()))


# ----------| Manejo de Datos Faltantes (Imputación) |----------

# Rellenar Edad con el promedio
promedio_edad = df["Edad"].mean().round(2)

for i in df.index:
    if pd.isna(df.loc[i, "Edad"]):
        df.loc[i, "Edad"] = promedio_edad

# ¿En qué situación usar el promedio sería una mala idea y sería mejor usar la mediana?

# Usar el promedio sería mala idea cuando existen valores extremos, por ejemplo personas con
# edades muy altas o muy bajas. En esos casos, la mediana es mejor porque no se ve afectada
# por valores extremos.

print("\n---------- Paso 2 (Resultados): Manejo de Datos Faltantes (Imputación) ----------\n\n"
    + str(df))
print("\n----- Total de valores nulos -----\n\n" + str(df.isna().sum()))


# ----------| Manejo de Datos Desbalanceados (Undersampling Manual) |----------

# Función de Undersampling
def undersampling(df):
    # Separar clases
    clase_0 = df[df["Compró_Producto"] == 0]
    clase_1 = df[df["Compró_Producto"] == 1]

    n_minoria = len(clase_1)

    # Seleccionar aleatoriamente filas de la clase mayoritaria
    indices_seleccionados = np.random.choice(
        clase_0.index,
        size=n_minoria,
        replace=False
    )

    clase_0_reducida = df.loc[indices_seleccionados]

    # Unir ambas clases
    df_balanceado = pd.concat([clase_0_reducida, clase_1])

    return df_balanceado.sample(frac=1).reset_index(drop=True)


df_balanced = undersampling(df.copy())

print("\n---------- Paso 3 (Resultados): Manejo de Datos Desbalanceados (Undersampling Manual) ----------\n\n"
    + str(df_balanced))
print("\n----- Distribución de clases en 'Compró_Producto' -----\n\n" 
    + str(df_balanced['Compró_Producto'].value_counts()))
