import pandas as pd
df = pd.read_excel("5_Base_madre.xlsx", sheet_name=0, engine="openpyxl")
#Hacer que los números dejen de ser interpretados como texto.
precios = pd.to_numeric(df["Precio_Bs"], errors="coerce")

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

#Se definen los límites para los valores extremos.
limite_inferior = q1 - 1.5 * riq
limite_superior = q3 + 1.5 * riq

es_extremo = (precios < limite_inferior) | (precios > limite_superior)

#Revisar y eliminar extremos (181 detectados, pero no se borran para evitar perder muchos datos).
print(f"Extremos detectados: {es_extremo.sum()}")
df = df.loc[~es_extremo].copy()

#Se guardan los datos en la base final.