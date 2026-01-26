# Universidad del Valle de Guatemala
# Curso: CC3085 - Inteligencia Artificial
# Task 3 – Métricas de Desempeño

import math

y_real = [100, 150, 200, 250, 300] # Valores reales
y_pred = [110, 140, 210, 240, 500] # Predicciones 

# Calcular el RMSE
def rmse(y_real, y_pred):    
    n = len(y_real)
    sum_err_cuadrados = 0
    
    for i in range(n):
        error = y_real[i] - y_pred[i]
        sum_err_cuadrados += error ** 2
    
    mse = sum_err_cuadrados / n
    rmse = math.sqrt(mse)
    
    return rmse


#Calcular el MAE
def mae(y_real, y_pred):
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
    print("\n---------- Resultados ----------")
    print(f"\nRMSE: {rmse:.2f}")
    print(f"\nMAE: {mae:.2f}")
    print("\n\n---------- Análisis ----------")
    print("\n1. ¿Cuál de las dos métricas penalizó más el error del último dato (el 500)?")
    print("\nComo se observa, el RMSE es mayor que el MAE; por tanto, el RMSE penalizó más el error del 500.")
    print("\n\n2. ¿Por qué esto es importante si estamos prediciendo, por ejemplo, dosis de medicamentos?")
    print("\nEs importante porque en aplicaciones críticas como la dosificación de medicamentos, es crucial minimizar los errores grandes que podrían tener consecuencias graves para la salud del paciente. El RMSE, al penalizar más los errores grandes, ayuda a identificar y reducir estos errores significativos en las predicciones.")
