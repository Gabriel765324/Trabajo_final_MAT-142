import pandas as pd
#Lectura de la base de datos.
df = pd.read_excel("3_Errores_corregidos.xlsx", sheet_name=0, engine="openpyxl")

#Extracción de las columnas de Unidad y Precio_Bs.
Unidades = df["Unidad"].tolist()
Valores = df["Precio_Bs"].tolist()
#Definición de los multiplicadores.
Multiplicadores = {
    "Libra": 2.20462,
    "Gramo": 1000,
    "Quintal": 0.0220462,
    "Arroba":  1 / 11.339809,
    "Mililitro": 1000,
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

#Corrección de unidades mal registradas.
Productos = df["Producto"].tolist()
Unidades = df["Unidad"].tolist()
Valores = df["Precio_Bs"].tolist()
Variedades = df["Variedad_calidad_presentacion"]
for i in range(len(Productos)):
    #Correcciones a malas anotaciones de aceite.
    if Productos[i] == "Aceite":
        if Valores[i] >= 90:
            Valores[i] /= 4.5
        elif Variedades[i] == "2L":
            Valores[i] /= 2
        elif Variedades[i] == "900ml":
            Valores[i] *= 10 / 9
        Unidades[i] = "Litro"
    if Productos[i] == "Alquiler de la vivienda (departamento 2d o 3d)" and Unidades[i] != "Metro cuadrado":
        Unidades[i] = "No usar."
    if Productos[i] == "Azúcar" and Unidades[i] == "Unidad":
        Unidades[i] = "Kilogramo"
    if Productos[i] == "Bebidas gaseosas Cocacola 2lt":
        Unidades[i] = "Litro"
    if Productos[i] == "Huevos":
        Unidades[i] = "Maple"
        Valores[i] *= 30
    if Productos[i] == "Leche pasteurizada (píl bolsa de 1 litro)":
        Unidades[i] = "Litro"
    if Productos[i] == "Manzana roja" and Unidades[i] == "Kilogramo":
        Unidades[i] = "No usar."
    if Productos[i] == "Tomate" and Unidades[i] == "Unidad":
        Unidades[i] = "No usar."
    if Productos[i] == "Azúcar" and Valores[i] >= 36:
        #Hay un grupo que puso kilogramos, pero escribió al lado que eran 5 kilogramos.
        Valores[i] /= 5

    #Uso de unidades más adecuadas para cada producto que las requiere.
    if Productos[i] == "Bebidas gaseosas Cocacola 2lt" and Unidades[i] != "No usar.":
        Valores[i] *= 2
        Unidades[i] = "2 litros"
        #Para ajustar que varios no colocaron 2 litros en la columna de Unidad.
        if Valores[i] >= 19:
            Valores[i] /= 2
    if Productos[i] in ["Cebolla morada sin cola", "Papa"] and Unidades[i] != "No usar.":
        Valores[i] *= 11.502
        Unidades[i] = "Arroba"
    if Productos[i] == "Mantequilla pil 200gr" and Unidades[i] != "No usar.":
        if Unidades[i] == "Kilogramo":
            Valores[i] /= 5
        Unidades[i] = "200 gramos"
    if Productos[i] == "Papel higiénico nacional normal" and Valores[i] >= 18 and Unidades[i] != "No usar.":
        #Un grupo registró 12 rollos de papel higiénico, pero no colocó en la columna Unidad que eran 12 unidades.
        Valores[i] /= 12
    if Productos[i] == "Tomate" and Unidades[i] != "No usar.":
        Valores[i] /= 2.20462
        Unidades[i] = "Libra"

#Aplicación de cambios.
df["Unidad"] = Unidades
df["Producto"] = Productos
df["Precio_Bs"] = Valores

sub_limpio = df[["Unidad"]].copy()
if sub_limpio["Unidad"].dtype == "object" or str(sub_limpio["Unidad"].dtype).startswith("string"):
    sub_limpio["Unidad"] = sub_limpio["Unidad"].astype("string").str.strip().replace("", pd.NA)
Tiene_no_usar = (
    sub_limpio.apply(lambda s: s.astype("string").str.strip() == "No usar.", axis=0)
    .any(axis=1)
)
df = df.loc[~Tiene_no_usar].copy()
print(f"Datos con unidades incorrectas: {Tiene_no_usar.sum()}.") #204
#Crear columna de folio.
df.insert(0, "Folio", [f"D{i:05d}" for i in range(1, len(df) + 1)])

#Guardado de los datos.
df.to_csv("4_Unidades_unificadas.csv", index=False, encoding="utf-8-sig")
df.to_excel("4_Unidades_unificadas.xlsx", index=False, engine="openpyxl")