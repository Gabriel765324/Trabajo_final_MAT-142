from pathlib import Path
import pandas as pd
Carpeta = Path("../Documentos")
Tablas = []
#Recorre todos los archivos .xlsx de la carpeta.
for Archivo in Carpeta.glob("*.xlsx"):
    #sheet_name=None devuelve un diccionario {nombre_hoja: DataFrame}
    hojas = pd.read_excel(Archivo, sheet_name=None, engine="openpyxl")
    for nombre_hoja, df in hojas.items():
        #Estos se usaron durante la creación original de la base de datos para identificar
        #y corregir errores en los archivos.
        #df["archivo_origen"] = Archivo.name
        #df["hoja_origen"] = nombre_hoja
        Tablas.append(df)
#Une todas las hojas y archivos en un solo DataFrame.
df_combinado = pd.concat(Tablas, ignore_index=True)
#Asegurar que exista "Código de grupo" como destino.
if "Código de grupo" not in df_combinado.columns:
    df_combinado["Código de grupo"] = pd.NA
#Variantes que apuntan al mismo dato (en orden de prioridad).
variantes = ["Código de grupo ", "Equipo", "Grupo", "Equipo_ID"]
for col in variantes:
    if col in df_combinado.columns:
        #Limpia cadenas vacías o solo espacios como nulos antes de combinar.
        valores = df_combinado[col].astype("string").str.strip()
        valores = valores.replace("", pd.NA)
        df_combinado["Código de grupo"] = df_combinado["Código de grupo"].astype("string").str.strip().replace("", pd.NA).combine_first(valores)

#Eliminar las columnas variantes ya unificadas (respetando "Código de grupo").
columnas_a_borrar = [c for c in variantes if c in df_combinado.columns and c != "Código de grupo"]
df_combinado = df_combinado.drop(columns=columnas_a_borrar)
col_objetivo = "Código de grupo"
if col_objetivo in df_combinado.columns:
    otras_columnas = [c for c in df_combinado.columns if c != col_objetivo]
    df_combinado = df_combinado[[col_objetivo] + otras_columnas]

#Creación de los archivos de las bases de datos.
df_combinado.to_excel("../Documentos/Base_de_datos.xlsx", index=False)
df_combinado.to_csv("../Documentos/Base_de_datos.csv", index=False, encoding="utf-8-sig")