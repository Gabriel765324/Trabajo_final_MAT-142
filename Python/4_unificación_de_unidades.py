import pandas as pd
#Lectura de la base de datos.
df = pd.read_excel("../Documentos/3_Errores_corregidos.xlsx", sheet_name=0, engine="openpyxl")

#Extracción de las columnas de Unidad y Precio_Bs.
Unidades = df["Unidad"].tolist()
Valores = df["Precio_Bs"].tolist()
#Definición de los multiplicadores.
Multiplicadores = {
    "Libra": 0.45359237,
    "Gramo": 0.001,
    "Quintal": 46,
    "Arroba": 11.502,
    "Mililitro": 0.001,
    "Litro": 1,
    "Kilogramo": 1,
    "Mes": 1,
    "Metro cuadrado": 1,
    "Unidad": 1
}
#Definición de las unidades unificadas.
Unidades_unificadas = {
    "Libra": "Kilogramo",
    "Gramo": "Kilogramo",
    "Quintal": "Kilogramo",
    "Arroba": "Kilogramo",
    "Mililitro": "Litro",
    "Litro": "Litro",
    "Kilogramo": "Kilogramo",
    "Mes": "Mes",
    "Unidad": "Unidad",
    "Metro cuadrado": "Metro cuadrado"
}
#Multiplicar los datos para que tengan la misma unidad de medida.
for i in range(len(Unidades)):
    Valores[i] *= Multiplicadores[Unidades[i]]
    Unidades[i] = Unidades_unificadas[Unidades[i]]

df["Unidad"] = Unidades
df["Precio_Bs"] = Valores

#Guardado de los datos.
df.to_csv("../Documentos/4_Unidades_unificadas.csv", index=False, encoding="utf-8-sig")
df.to_excel("../Documentos/4_Unidades_unificadas.xlsx", index=False, engine="openpyxl")