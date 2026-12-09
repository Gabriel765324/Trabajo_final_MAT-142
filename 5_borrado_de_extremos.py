import pandas as pd
#Lectura de la base de datos.
df = pd.read_excel("4_Unidades_unificadas.xlsx", sheet_name=0, engine="openpyxl")
#Hacer que los números dejen de ser interpretados como texto.
precios = pd.to_numeric(df["Precio_Bs"], errors="coerce")
Productos = df["Producto"]
#Separar el alquiler de los demás datos.
es_alquiler_separado = (
    df["Producto"] == "Alquiler de la vivienda (departamento 2d o 3d)"
) & (df["Unidad"].isin(["Mes", "Metro cuadrado"]))
#Para alquiler en Mes o Metro cuadrado, separa por (Producto, Unidad);
#para el resto de productos, agrupa solo por Producto.
clave_grupo = df["Producto"].where(
    ~es_alquiler_separado,
    df["Producto"] + " | " + df["Unidad"],
)
#Se obtienen los cuartiles y el rango intercuartil.
q1 = precios.groupby(clave_grupo).transform(lambda s: s.quantile(0.25))
q3 = precios.groupby(clave_grupo).transform(lambda s: s.quantile(0.75))
riq = q3 - q1
#Se definen los límites para los valores tan extremos que están mal.
limite_inferior = q1 - 1.5 * riq
limite_superior = q3 + 1.5 * riq
es_extremo = ((precios < limite_inferior) | (precios > limite_superior))
df = df.loc[~es_extremo].copy()
print(es_extremo.sum(), "elementos extremos.") #451

#Crear columna de folio.
df.insert(0, "Folio", [f"D{i:05d}" for i in range(1, len(df) + 1)])
#Se guardan los datos en la base final.
df.to_csv("Base_madre.csv", index=False, encoding="utf-8-sig")
df.to_excel("Base_madre.xlsx", index=False, engine="openpyxl")