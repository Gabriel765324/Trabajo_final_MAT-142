import pandas as pd
#Lectura de la base de datos.
df = pd.read_excel("1_Columnas_innecesarias_quitadas.xlsx", sheet_name=0, engine="openpyxl")
#Selección de las columnas.
Columnas = ["Ciudad", "Zona", "Mercado"]
for Columna in Columnas:
    df[Columna] = (
        df[Columna]
        .astype("string")
        .str.replace("_", " ", regex=False) #Cambiar guiones bajos por espacios.
        .str.replace(".", " ", regex=False) #Cambiar puntos por espacios.
        .str.replace(r"\s+", " ", regex=True) #Cambiar estacios juntos por un solo espacio.
        .str.strip() #Quitar espacios al inicio y al final.
        .str.title() #Cambiar cada primera letra por mayúscula y el resto por minúscula.
    )
    #Diccionario para los reemplazos.
    df[Columna] = df[Columna].replace({
        "Haiti": "Haití",
        "Mercado Campesino": "Campesino",
        "Villa Fatima": "Villa Fátima",
        "Mercado 29 De Enero": "Chasquipampa",
        "Mercado Satélite": "Ciudad Satélite",
        "Mercado Uruguay": "Uruguay",
        "Mercado De Achumani": "Achumani",
        "Satelite": "Ciudad Satélite",
        "Cementerio General.": "Cementerio General",
        "Mercado Miraflores": "Miraflores",
        "Mercado Rodríguez": "Rodríguez",
        "Mercado Modelo Yungas": "Yungas",
        "Mercado Lanza": "Lanza",
        "Mercado De Los Pinos": "Los Pinos",
        "Satélite": "Ciudad Satélite",
        "Mercado Los Pinos": "Los Pinos",
        "Mercado De Villa Dolores": "Villa Dolores",
        "Mercado San José": "Ciudad Satélite",
        "Mercado De Sopocachi": "Sopocachi",
        "Mercado Camacho": "Camacho",
        "Mercado De Obrajes": "Obrajes",
        "Mercado Rodriguez": "Rodríguez",
        "Mercado Modelo Irpavi": "Irpavi",
        "Mercado Miflores": "Miraflores",
        "Mercado Haiti": "Haití",
        "Mercado Yungas": "Yungas",
        "Mercado Hatí": "Haití",
        "Mercado De Irpavi": "Irpavi",
        "Rodriguez": "Rodríguez",
        "Mercado Villa Dolores": "Villa Dolores",
        "Mercado De Villa Fátima": "Villa Fátima",
        "Mercado Sopocachi": "Sopocachi",
        "Mercado Irpavi": "Irpavi",
        "Mercado 8 De Diciembre": "Chasquipampa",
        "Mercado Cementerio General": "Cementerio General",
        "Mercado De Miraflores": "Miraflores",
        "Mercado De Uruguay": "Uruguay",
        "Mercado Chasquipampa": "Chasquipampa",
        "Mercado De Chasquipampa": "Chasquipampa",
        "Mercado Del Cementerio General": "Cementerio General",
        "Macrodistrito Max Paredes" : "14 De Septiembre",
        "Casco Urbano Central" : "Centro",
        "Los Pinos (Zona Sur)" : "Los Pinos",
        "Villa Dolores (El Alto)" : "Villa Dolores",
        "San Pedro ( Gran Poder)" : "San Pedro",
        "El Tejar" : "Callampaya",
        "Max Paredes" : "Callampaya",
        "Zona 14 De Septiembre" : "14 De Septiembre",
        "Mcrodistrito" : "Centro",
        "Sur" : "Achumani",
        "Cementerio" : "Callampaya",
        "Max Paredes Pe" : "14 De Septiembre",
        "Zona Sur" : "Los Pinos",
        "16 De Julio": "Obrajes",
        "16": "Villa Dolores",
        "8": "Los Pinos",
        "10": "Sopocachi"
    })
#Algunos otros cambios para columnas específicas.
df["Mercado"] = df["Mercado"].replace({"Ciudad Satélite": "San José"})
df["Zona"] = df["Zona"].replace({"El Alto": "Ciudad Satélite"})
#Algunos cambios en precios raros.
df["Precio_Bs"] = df["Precio_Bs"].replace({
    "14-15": "14",
    "3x10 - 4x10": str(10 / 3),
    "3x10": str(10 / 3),
    "Verde: 20 - Azul: 19": "20",
    "azul 28 amarillo 20": "28",
    "18 azul 25": "18"
})
#Diccionario para nombres de productos.
diccionario_productos = {
    # --- Códigos (con y sin espacio no separable \xa0) ---
    "\xa011110101": "No usar.",
    "11110101": "No usar.",
    "\xa001120102": "No usar.",
    "01120102": "No usar.",
    "\xa004110101": "No usar.",
    "04110101": "No usar.",
    "\xa001220201": "No usar.",
    "01220201": "No usar.",
    "\xa001120601": "No usar.",
    "01120601": "No usar.",
    "\xa001110101": "No usar.",
    "01110101": "No usar.",
    "\xa001140102": "No usar.",
    "01140102": "No usar.",
    "\xa012130403": "No usar.",
    "12130403": "No usar.",
    "\xa001140401": "No usar.",
    "01140401": "No usar.",
    "\xa001110301": "No usar.",
    "01110301": "Arroz",
    "\xa001170129": "No usar.",
    "01170129": "No usar.",
    "\xa001170112": "No usar.",
    "01170112": "No usar.",
    "\xa001160147": "No usar.",
    "01160147": "No usar.",
    "\xa001150101": "No usar.",
    "01150101": "No usar.",
    "\xa001170201": "No usar.",
    "01170201": "No usar.",
    "\xa001180101": "No usar.",
    "01180101": "No usar.",
    "\xa001150201": "No usar.",
    "01150201": "No usar.",

    # --- Aceite ---
    "Aceite": "Aceite",
    "Aceite ": "Aceite",
    "aceite": "Aceite",
    "Aceite.": "Aceite",
    "Botella de aceite (Marca FINO de 1 lt)": "Aceite",

    # --- Almuerzo ---
    "Almuerzo": "Almuerzo",
    "Almuerzo.": "Almuerzo",
    "almuerzo": "Almuerzo",
    "Almuerzo pensionado": "Almuerzo",
    "Almuerzo no pensionado": "Almuerzo",

    # --- Alquiler de la vivienda (departamento 2d o 3d) ---
    "Alquiler de la vivienda (departamento 2d o 3d)": "Alquiler de la vivienda (departamento 2d o 3d)",
    "Alquiler de la vivienda": "Alquiler de la vivienda (departamento 2d o 3d)",
    "Alquiler de vivienda": "Alquiler de la vivienda (departamento 2d o 3d)",
    "Alquiler de la vivienda ": "Alquiler de la vivienda (departamento 2d o 3d)",
    "Vivienda": "Alquiler de la vivienda (departamento 2d o 3d)",
    "Alquiler de la vivienda (2d o 3d)": "Alquiler de la vivienda (departamento 2d o 3d)",
    "Alquiler": "Alquiler de la vivienda (departamento 2d o 3d)",
    "alquiler a la vivienda": "Alquiler de la vivienda (departamento 2d o 3d)",
    "Alquiler de departamento": "Alquiler de la vivienda (departamento 2d o 3d)",
    "alquiler de la vivienda": "Alquiler de la vivienda (departamento 2d o 3d)",

    # --- Arroz ---
    "Arroz": "Arroz",
    "Arroz a Granel": "Arroz",
    "Arroz.": "Arroz",
    "arroz ": "Arroz",

    # --- Azúcar ---
    "Azúcar": "Azúcar",
    "Bolsa de azucar (Marca Aguai de 1kg)": "Azúcar",
    "Azúcar.": "Azúcar",
    "Azucar": "Azúcar",
    "azucar ": "Azúcar",

    # --- Bebidas gaseosas Cocacola 2lt ---
    "Bebidas gaseosas Cocacola 2lt": "Bebidas gaseosas Cocacola 2lt",
    "Gaseosa": "Bebidas gaseosas Cocacola 2lt",
    "Coca cola": "Bebidas gaseosas Cocacola 2lt",
    "Gaseosas Cocacola 2lt": "Bebidas gaseosas Cocacola 2lt",
    "Bebidas gaseosas.": "Bebidas gaseosas Cocacola 2lt",
    "Coca Cola 2L": "Bebidas gaseosas Cocacola 2lt",
    "Bebida gaseosa": "Bebidas gaseosas Cocacola 2lt",
    "Bebidas gaseosas": "Bebidas gaseosas Cocacola 2lt",
    "Coca-Cola 2L": "Bebidas gaseosas Cocacola 2lt",
    "Coca Cola 2Lt": "Bebidas gaseosas Cocacola 2lt",
    "B.g Coca 2L": "Bebidas gaseosas Cocacola 2lt",
    "Coca-Cola de 2 litros": "Bebidas gaseosas Cocacola 2lt",
    "Coca Cola ": "Bebidas gaseosas Cocacola 2lt",
    "Cocacola 2lt": "Bebidas gaseosas Cocacola 2lt",
    "Bebidas gaseosas Coca Cola": "Bebidas gaseosas Cocacola 2lt",
    "Refresco ": "Bebidas gaseosas Cocacola 2lt",

    # --- Carne de pollo ---
    "Carne de pollo": "Carne de pollo",
    "Carne de pollo.": "Carne de pollo",
    "Pollo": "Carne de pollo",
    "carne de pollo ": "Carne de pollo",
    "pollo": "Carne de pollo",
    "Carne de Pollo": "Carne de pollo",

    # --- Carne de res sin hueso ---
    "Carne de res sin hueso": "Carne de res sin hueso",
    "Carne de res": "Carne de res sin hueso",
    "Carne de res sin hueso.": "Carne de res sin hueso",
    "Carne": "Carne de res sin hueso",
    "Carne de res(sin hueso)": "Carne de res sin hueso",
    "Carne de res(con hueso)": "Carne de res sin hueso",
    "carne de res sin hueso ": "Carne de res sin hueso",
    "Carne de Res ": "Carne de res sin hueso",
    "C de res": "Carne de res sin hueso",
    "Res": "Carne de res sin hueso",

    # --- Cebolla morada sin cola ---
    "Cebolla morada sin cola": "Cebolla morada sin cola",
    "Cebolla": "Cebolla morada sin cola",
    "Cebolla morada sin cola.": "Cebolla morada sin cola",
    "cebolla morada sin cola ": "Cebolla morada sin cola",
    "Cebolla sin cola": "Cebolla morada sin cola",
    "cebollla morada": "Cebolla morada sin cola",
    "Cebolla morada": "Cebolla morada sin cola",

    # --- Huevos (unidad) ---
    "Huevos (unidad)": "Huevos (unidad)",
    "Huevos": "Huevos (unidad)",
    "Huevo": "Huevos (unidad)",
    "Huevos ": "Huevos (unidad)",
    "Huevos.": "Huevos (unidad)",
    "huevos": "Huevos (unidad)",
    "HUEVOS": "Huevos (unidad)",
    "huevos (unidad)": "Huevos (unidad)",

    # --- Leche pasteurizada (píl bolsa de 1 litro) ---
    "Leche pasteurizada (píl bolsa de 1 litro)": "Leche pasteurizada (píl bolsa de 1 litro)",
    "leche": "Leche pasteurizada (píl bolsa de 1 litro)",
    "Leche": "Leche pasteurizada (píl bolsa de 1 litro)",
    "Leche pil": "Leche pasteurizada (píl bolsa de 1 litro)",
    "Leche Pil": "Leche pasteurizada (píl bolsa de 1 litro)",
    "Leche pasteurizada (Pil bolsa de 1 lt)": "Leche pasteurizada (píl bolsa de 1 litro)",
    "Leche (píl bolsa de 1LT)": "Leche pasteurizada (píl bolsa de 1 litro)",
    "Leche pasteurizada.": "Leche pasteurizada (píl bolsa de 1 litro)",
    "Leche Pasteurizada": "Leche pasteurizada (píl bolsa de 1 litro)",
    "Leche pasterurizada": "Leche pasteurizada (píl bolsa de 1 litro)",
    "Leche pasteurizada ": "Leche pasteurizada (píl bolsa de 1 litro)",
    "leche pasteirizada": "Leche pasteurizada (píl bolsa de 1 litro)",
    "Leche pasteurizada PIL": "Leche pasteurizada (píl bolsa de 1 litro)",
    "Leche (píl de 1LT)": "Leche pasteurizada (píl bolsa de 1 litro)",
    "LECHE PIL(1 LITRO)": "Leche pasteurizada (píl bolsa de 1 litro)",
    "leche pasteurizada": "Leche pasteurizada (píl bolsa de 1 litro)",

    # --- Mantequilla pil 200gr ---
    "Mantequilla pil 200gr": "Mantequilla pil 200gr",
    "Mantequilla": "Mantequilla pil 200gr",
    "Mantequilla Pil 200gr.": "Mantequilla pil 200gr",
    "Mantequilla.": "Mantequilla pil 200gr",
    "Mantequilla (pil 200g)": "Mantequilla pil 200gr",
    "Mantequilla ": "Mantequilla pil 200gr",
    "Mantequill Pil 200g": "Mantequilla pil 200gr",
    "M pil 200gr": "Mantequilla pil 200gr",
    "Mantequilla PIL": "Mantequilla pil 200gr",
    "Mantequilla pil 200 gr": "Mantequilla pil 200gr",
    "Mantequilla pil": "Mantequilla pil 200gr",
    "mantequilla": "Mantequilla pil 200gr",
    "Mantequilla pil": "Mantequilla pil 200gr",
    "mantequilla pil": "Mantequilla pil 200gr",
    "MANTEQUILLA PIL": "Mantequilla pil 200gr",

    # --- Manzana roja ---
    "Manzana roja": "Manzana roja",
    "Manzana": "Manzana roja",
    "Manzana roja.": "Manzana roja",
    "manzana roja ": "Manzana roja",
    "M roja": "Manzana roja",
    "Manazana roja": "Manzana roja",
    "Manzana Roja": "Manzana roja",

    # --- Pan corriente marraqueta ---
    "Pan corriente marraqueta": "Pan corriente marraqueta",
    "Pan": "Pan corriente marraqueta",
    "Pan marraqueta": "Pan corriente marraqueta",
    "Pan corriente marraqueta.": "Pan corriente marraqueta",
    "Marraqueta": "Pan corriente marraqueta",
    "Pan corriente": "Pan corriente marraqueta",
    "Pan corriente (marraqueta)": "Pan corriente marraqueta",
    "pan corriendo marraqueta ": "Pan corriente marraqueta",
    "Pan Marra": "Pan corriente marraqueta",
    "Pan corriente ": "Pan corriente marraqueta",
    "pan corriente marraqueta": "Pan corriente marraqueta",

    # --- Papa ---
    "papa": "Papa",
    "Papa": "Papa",
    "Papa ": "Papa",
    "Papa.": "Papa",

    # --- Papel higiénico nacional normal ---
    "Papel higiénico nacional normal": "Papel higiénico nacional normal",
    "Papel higiénico": "Papel higiénico nacional normal",
    "Papel higiénico nacional": "Papel higiénico nacional normal",
    "Papel higiénico nacional normal.": "Papel higiénico nacional normal",
    "Papel Nacional ": "Papel higiénico nacional normal",
    "Papel H": "Papel higiénico nacional normal",
    "Papel Nacional": "Papel higiénico nacional normal",
    "Papel higienico": "Papel higiénico nacional normal",
    "papel higienico nacional normal ": "Papel higiénico nacional normal",
    "Papel higiénico naciona": "Papel higiénico nacional normal",
    "papel higienico nacional": "Papel higiénico nacional normal",
    "Papel Higenico normal Nacional": "Papel higiénico nacional normal",
    "Papel Higiénico": "Papel higiénico nacional normal",
    "Papel higienico nacional": "Papel higiénico nacional normal",
    "Producto": "Papel higiénico nacional normal",

    # --- Tomate ---
    "tomate": "Tomate",
    "Tomate": "Tomate",
    "Tomate pera": "Tomate",
    "Tomate.": "Tomate",
    "tomote ": "Tomate",
}

df["Producto"] = (
    df["Producto"]
    .astype("string")
    .str.replace("\xa0", "", regex=False) #Borra separadores de texto.
    .str.replace(r"\s+", " ", regex=True) #Cambia espacios extra solo por un espacio.
    .str.strip() #Borra espacios en los extremos.
)

#Limpia también las claves del diccionario de la misma forma para asegurar coincidencia exacta.
diccionario_limpio = {
    k.replace("\xa0", "").strip(): v
    for k, v in diccionario_productos.items()
}

df["Producto"] = df["Producto"].replace(diccionario_limpio) #Aplicación del diccionario.
diccionario_limpio = { "Huevos (unidad)" : "Huevos" }
df["Producto"] = df["Producto"].replace(diccionario_limpio)

#Estandarización de fechas.
df["Fecha_YYYY-MM-DD"] = (
    df["Fecha_YYYY-MM-DD"]
    .astype("string")
    .str.replace(" 00:00:00", "", regex=False)
    .str.strip()
)
fechas = pd.to_datetime(df["Fecha_YYYY-MM-DD"], format="mixed", dayfirst=True, errors="coerce")
df["Fecha_YYYY-MM-DD"] = fechas.dt.strftime("%Y-%m-%d")

#Limpieza de números.
limpio = (
    df["Precio_Bs"]
    .astype("string")
    .str.replace(",", ".", regex=False)
    .str.strip()
)
df["Precio_Bs"] = pd.to_numeric(limpio, errors="coerce")

#Diccionario para estandarizar unidades.
Diccionario_de_unidades = {
    "1L": "Litro",
    "1kg": "Kilogramo",
    "1lb": "Libra",
    "kg": "Kilogramo",
    "litro": "Litro",
    "2L": "2 Litro",
    "2 L": "2 Litro",
    "200 g": "200 Gramo",
    "1 libra": "Libra",
    "1 unidad": "Unidad",
    "1 kilogramo": "Kilogramo",
    "1 almuerzo": "Unidad",
    "1 kg": "Kilogramo",
    "1 L": "Litro",
    "Almuerzo": "Unidad",
    "kilogramo (kg)": "Kilogramo",
    "unidad botella": "2 Litro",
    "kilo (kg)": "Kilogramo",
    "bolsa (unidad)": "Litro",
    "libra": "Libra",
    "botella litro": "Litro",
    "kilo": "Kilogramo",
    "paquete individual": "200 Gramo",
    "Cuarta": "0.25 Arroba",
    "Kilogramo.": "Kilogramo",
    "3 litros.": "3 Litro",
    "Unidad.": "Unidad",
    "Litro.": "Litro",
    "12 unidades.": "12 Unidad",
    "30 unidades.": "30 Unidad",
    "Libra.": "Libra",
    "3 unidades.": "3 Unidad",
    "1/4 @.": "0.25 Arroba",
    "900 gramos.": "900 Gramo",
    "800 mililitros.": "800 Mililitro",
    "4 unidades.": "4 Unidad",
    "arroba": "Arroba",
    "kilogramo": "Kilogramo",
    "900 ml": "900 Mililitro",
    "1 Litro Fino-Crisol": "Litro",
    "SOPA - SEGUNDO - POSTRE": "Unidad",
    "Libra/ a granel desenvasado": "Libra",
    "libra a granel desenvasado": "Libra",
    "Kg Pulpa / filete": "Kilogramo",
    "litros": "Litro",
    "30 HUEVOS MAPLE": "30 Unidad",
    "1 litro en bolsa": "Litro",
    "200 gramos envasado pil": "200 Gramo",
    "arroba @": "Arroba",
    "6 rollos NACIONAL": "6 Unidad",
    "un kilo": "Kilogramo",
    "Libra (4-3 tomates)": "Libra",
    "P1 y P3: 1 Litro / P2: 2 Litros": "Litro",
    "Kg /envasado": "Kilogramo",
    "kg envasado": "Kilogramo",
    "12 rollos": "12 Unidad",
    "un kilo filete": "Kilogramo",
    "1 Litro Fino-Fino light": "Litro",
    "kg envasado Guabira Aguai": "Kilogramo",
    "maple 30": "30 Unidad",
    "plato": "Unidad",
    "botella 2 L": "2 Litro",
    "bolsa 1 L": "Litro",
    "paquete 12 rollos": "12 Unidad",
    "unidad 200 g": "200 Gramo",
    "paquete 24 rollos": "24 Unidad",
    "paquete 6 rollos": "6 Unidad",
    "paquete de 12": "12 Unidad",
    "rollo": "Unidad",
    "botella": "2 Litro",
    "6 lb": "6 Libra",
    "bolsa": "Litro",
    "envase": "200 Gramo",
    "menú": "Unidad",
    "cuarto": "0.25 Arroba",
    "L": "Litro",
    "900ml": "900 Mililitro",
    "200g": "200 Gramo",
    "2 litros (lt)": "2 Litro",
    "bolsa de 1 litro": "Litro",
    "paquete de 24 unidades": "24 Unidad",
    "botella de 1 litro": "Litro",
    "200 gr": "200 Gramo",
    "kilogramos": "Kilogramo",
    "libra ": "Libra",
    "cuartilla": "0.25 Arroba",
    "bidon 5 litros ": "5 Litro",
    "unidad (200g)": "200 Gramo",
    "1/4": "0.25 Arroba",
    "2lt": "2 Litro",
    "Docena": "12 Unidad",
    "Maple": "30 Unidad",
    "Botella 2 litros": "2 Litro",
    "Bolsa 1 litro": "Litro",
    "Paquete (20 rollos)": "20 Unidad",
    "Maple (30 unidades)": "30 Unidad",
    "Cuarta (6 libras)": "0.25 Arroba",
    "Bidón 5 litros": "5 Litro",
    "Arroba (25 libras)": "Arroba",
    "Envase 200 gr": "200 Gramo",
    "Paquete (12 unidades)": "12 Unidad",
    "Paquete (24 unidades)": "24 Unidad",
    "Gramos": "Gramo",
    "½ libra": "0.25 Libra",
    "24 rollos": "24 Unidad",
    "5 litros": "5 Litro",
    "100 g": "100 Gramo",
    "5 kg": "5 Kilogramo",
    "1 lt": "Litro",
    "5 lb": "5 Libra",
    "3 lb": "3 Libra",
    "4 lb": "4 Libra",
    "1 Arroba": "Arroba",
    "1 Maple ": "30 Unidad",
    "5kg": "5 Kilogramo",
    "200gr": "200 Gramo",
    "1 menú": "Unidad",
    "1 botella": "2 Litro",
    "1 bolsa de 1 L": "Litro",
    "2 lt": "2 Litro",
    "1 u": "Unidad",
    "12 u": "12 Unidad",
    "1u": "Unidad",
    "410 gramos": "410 Gramo",
    "cuarta @": "0.25 Arroba",
    "@": "Arroba",
    "gramo": "Gramo",
    "gramos": "Gramo",
    "unidades": "Unidad",
    "litros": "Litro",
    "cuarta": "0.25 Arroba",
    "libra (4-3 tomates)": "3 Unidad",
    "botella 2L": "2 Litro",
    "Paquete 6 rollos": "6 Unidad",
    "paquete (4 rollos)": "4 Unidad",
    "Plato completo": "Unidad",
    "lb": "Libra",
    "Rollos": "Unidad",
    "Kg": "Kilogramo",
    " 1kg": "Kilogramo",
    "Plato": "Unidad",
    "gr": "Gramo",
    "Kilo": "Kilogramo",
    "maple": "30 Unidad",
    "1": "Unidad",
    "4": "4 Unidad",
    "3": "3 Unidad",
    "6": "6 Unidad",
    "24": "24 Unidad",
    "12": "12 Unidad",
    "7": "7 Unidad",
    "5": "5 Unidad",
    "16": "16 Unidad",
    1: "Unidad",
    4: "4 Unidad",
    3: "3 Unidad",
    6: "6 Unidad",
    24: "24 Unidad",
    12: "12 Unidad",
    7: "7 Unidad",
    5: "5 Unidad",
    16: "16 Unidad",
    "monton": "No usar.",
    "1 paquete": "No usar.",
    "paquete": "No usar.",
    "caja": "No usar.",
    "Paquete": "No usar.",
    "Departamento 2d o 3d": "No usar.",
    "mt2": "Metro cuadrado",
    "mes": "Mes",
    "Mensual": "Mes",
    "1 mes": "Mes",
    "45 m2": "45 Metro cuadrado",
    "150m2": "150 Metro cuadrado"
}
#Aplicación del diccionario.
df["Unidad"] = df["Unidad"].replace(Diccionario_de_unidades)
#Extracción de los números de las unidades (por ejemplo, en 2 Litro extrae el 2).
unidad_str = df["Unidad"].astype("string").str.replace(",", ".", regex=False)
cantidad = pd.to_numeric(
    unidad_str.str.extract(r"(\d+(?:\.\d+)?)", expand=False),
    errors="coerce"
)

#Rellenar números faltantes con 1.
factor_unidad = cantidad.fillna(1.0)

#Evitar división entre cero.
factor_unidad = factor_unidad.where(factor_unidad > 0, pd.NA)

#Dividir el precio para llevarlo a precio por 1 unidad de medida.
df["Precio_Bs"] = df["Precio_Bs"] / factor_unused if False else df["Precio_Bs"] / factor_unidad
s_unidad = df["Unidad"].astype("string").str.strip()

#Quitar los números de los nombres de las unidades.
sin_numero = s_unidad.str.replace(r"^\d+(?:[.,]\d+)?\s*", "", regex=True).str.strip()

#Si quedó vacío, conserva el valor original limpio.
df["Unidad"] = sin_numero.where(sin_numero != "", s_unidad)

#Guardar los cambios.
df.to_csv("2_Nombres_estandarizados.csv", index=False, encoding="utf-8-sig")
df.to_excel("2_Nombres_estandarizados.xlsx", index=False, engine="openpyxl")