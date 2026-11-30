import pandas as pd
#Lectura de la base de datos.
df = pd.read_excel("../Documentos/2_Nombres_estandarizados.xlsx", sheet_name=0, engine="openpyxl")
#Reemplazos faltantes en el diccionario.
df["Unidad"] = df["Unidad"].replace({
    "litros": "Litro",
    "Litros": "Litro",
    "gramos": "Gramo",
    "GRAMOS": "Gramo",
    "Kg": "Kilogramo",
    "Rollo": "Unidad",
    "Rollos": "Unidad",
    "unidades": "Unidad",
    "unidad": "Unidad",
    "Unidades": "Unidad",
    "arroba": "Arroba",
    "litro": "Litro",
    "LITRO": "Litro"
})

#Columnas para revisar.
cols_clave = [
    "Código de grupo",
    "Ciudad",
    "Mercado",
    "Zona",
    "Fecha_YYYY-MM-DD",
    "Producto",
    "Unidad",
    "Precio_Bs",
]

#Trata cadenas vacías o solo espacios como nulos en columnas de texto.
sub_limpio = df[cols_clave].copy()
for col in cols_clave:
    if sub_limpio[col].dtype == "object" or str(sub_limpio[col].dtype).startswith("string"):
        sub_limpio[col] = sub_limpio[col].astype("string").str.strip().replace("", pd.NA)

#Detecta filas donde falte al menos un dato en esas columnas.
falta_dato = sub_limpio.isna().any(axis=1)

#Detecta filas donde alguna de esas columnas sea exactamente "No usar."
tiene_no_usar = (
    sub_limpio.apply(lambda s: s.astype("string").str.strip() == "No usar.", axis=0)
    .any(axis=1)
)

#Detecta filas donde Precio_Bs sea menor o igual a 0.
precio_num = pd.to_numeric(df["Precio_Bs"], errors="coerce")
precio_cero = precio_num <= 0

#Elimina las filas que cumplan cualquiera de las condiciones para considerarse mal registrada.
a_eliminar = falta_dato | tiene_no_usar | precio_cero
df = df.loc[~a_eliminar].copy()

#Ver cuántos datos se eliminó (fueron 849).
print(f"Filas con datos faltantes: {falta_dato.sum()}")
print(f"Filas con 'No usar.': {tiene_no_usar.sum()}")
print(f"Total de filas eliminadas: {(falta_dato | tiene_no_usar).sum()}")

#Extracción de las columnas de Mercado y Zona.
Lista_de_mercados = df["Mercado"].tolist()
Lista_de_zonas = df["Zona"].tolist()
#Creación del diccionario de zonas de cada mercado.
Diccionario_de_zonas = {
    "Haití": "Miraflores",
    "Campesino": "Villa Santa Rosa",
    "Yungas": "Miraflores",
    "Lanza": "Centro",
    "Villa Dolores": "Villa Dolores",
    "Achumani": "Achumani",
    "Villa Fátima": "Villa Fátima",
    "Chasquipampa": "Chasquipampa",
    "San José": "Ciudad Satélite",
    "Uruguay": "14 de Septiembre",
    "Cementerio General": "Callampaya",
    "Miraflores": "Miraflores",
    "Rodríguez": "San Pedro",
    "Los Pinos": "Los Pinos",
    "Obrajes": "Obrajes",
    "Sopocachi": "Sopocachi",
    "Camacho": "Centro",
    "Irpavi": "Irpavi"
}
#Aplicación del diccionario.
for i in range(len(Lista_de_mercados)):
    Lista_de_zonas[i] = Diccionario_de_zonas[Lista_de_mercados[i]]
df["Zona"] = Lista_de_zonas

#Guardar los datos.
df.to_csv("../Documentos/3_Errores_corregidos.csv", index=False, encoding="utf-8-sig")
df.to_excel("../Documentos/3_Errores_corregidos.xlsx", index=False, engine="openpyxl")