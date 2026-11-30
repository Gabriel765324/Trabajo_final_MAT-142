import pandas as pd
#Lectura de la base de datos.
df = pd.read_excel("../Documentos/4_Unidades_unificadas.xlsx", sheet_name=0, engine="openpyxl")
#Hacer que los números dejen de ser interpretados como texto.
Contador_de_borrados = 0
while True:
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

    Contador_de_borrados += es_extremo.sum()
    df = df.loc[~es_extremo].copy()
    if es_extremo.sum() == 0:
        break

print(Contador_de_borrados, "elementos fueron borrados.") #1120
#Se guardan los datos en la base final.
df.to_csv("../Documentos/5_Base_madre.csv", index=False, encoding="utf-8-sig")
df.to_excel("../Documentos/5_Base_madre.xlsx", index=False, engine="openpyxl")