# Universidad del Valle de Guatemala
# Curso: CC3085 - Inteligencia Artificial
# Task 3 – Métricas de Desempeño

import math

y_real = [100, 150, 200, 250, 300] # Valores reales
y_pred = [110, 140, 210, 240, 500] # Predicciones 

def rmse(y_real, y_pred):
    # Calcular el RMSE
    
    n = len(y_real)
    sum_err_cuadrados = 0
    
    for i in range(n):
        error = y_real[i] - y_pred[i]
        sum_err_cuadrados += error ** 2
    
    mse = sum_err_cuadrados / n
    rmse = math.sqrt(mse)
    
    return rmse
    
    
def mae(y_real, y_pred):
    #Calcular el MAE
    n = len(y_real)
    sum_err_abs = 0
    
    for i in range(n):
        error = abs(y_real[i] - y_pred[i])
        sum_err_abs += error
    
    mae = sum_err_abs / n
    
    return mae
    
__main__ = "__main__"
if __name__ == __main__:
    # Métricas de desempeño
    rmse = rmse(y_real, y_pred)
    mae = mae(y_real, y_pred)
    
    n = len(y_real)
    print(f"\nTotal de muestras: {n}")
    
    # Análisis
    print("\nANÁLISIS")
    print(f"\nRMSE ({rmse:.2f})")
    print(f"\nMAE ({mae:.2f})")
    print(f"Como podemos observar, el RMSE es mayor que el MAE. Por ende, el RMSE penalizó más el error del 500.")
    print("\n¿Por qué es importante en predicción de dosis de medicamentos?")
    print("Un error grande en dosis puede ser fatal, provocando sobredosis o muerte de un paciente.")
   
    
    
