import pandas as pd
#Lectura de la base de datos unificada.
df = pd.read_excel("Base_de_datos.xlsx", sheet_name=0, engine="openpyxl")
#Ver los nombres exactos de las columnas antes de borrar.
print(df.columns.tolist())
#Quitar las columnas que no son necesarias.
#Entrada que se usó.
"""
Equipo
Paralelo
Grupo
Oferta
Código de grupo 
Disponible_SINo
Equipo_ID
Unnamed: 10
Puesto_ID
Oferta_SiNo
Disponible_SiNo
Paralelo 
Disponible_Si/No
Finalizar.
"""
columnas_a_quitar = []
x = ""
while True:
    x = input()
    if x == "Finalizar.":
        break
    columnas_a_quitar.append(x)
df_limpio = df.drop(columns=columnas_a_quitar, errors="ignore")
#Guardar los datos en archivos nuevos.
df_limpio.to_csv("1_Columnas_innecesarias_quitadas.csv", index=False, encoding="utf-8-sig")
df_limpio.to_excel("1_Columnas_innecesarias_quitadas.xlsx", index=False, engine="openpyxl")