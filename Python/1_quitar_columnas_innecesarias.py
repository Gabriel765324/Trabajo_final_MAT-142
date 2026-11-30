import pandas as pd
#Lectura de la base de datos unificada.
df = pd.read_excel("../Documentos/Base_de_datos.xlsx", sheet_name=0, engine="openpyxl")
#Quitar las columnas que no son necesarias.
columnas_a_quitar = ["Equipo", "Paralelo", "Grupo", "Oferta", "Código de grupo ", "Disponible_SINo", "Equipo_ID",
                     "Unnamed: 10", "Puesto_ID", "Oferta_SiNo", "Disponible_SiNo", "Paralelo ", "Disponible_Si/No"]
df_limpio = df.drop(columns=columnas_a_quitar, errors="ignore")
#Guardar los datos en archivos nuevos.
df_limpio.to_csv("../Documentos/1_Columnas_innecesarias_quitadas.csv", index=False, encoding="utf-8-sig")
df_limpio.to_excel("../Documentos/1_Columnas_innecesarias_quitadas.xlsx", index=False, engine="openpyxl")