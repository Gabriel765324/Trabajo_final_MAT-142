# ==============================================================================
# 0. CARGA DE LIBRERÍAS (similar a "import ... as ..." en Python)
# ==============================================================================
library(readxl)   # Permite leer archivos de Excel (.xlsx, .xls)
library(dplyr)    # Permite manipular tablas con verbos claros (mutate, filter, group_by, summarise, arrange)
library(ggplot2)  # Librería principal para crear gráficos estadísticos en capas
library(stringr)  # Funciones para limpiar y manipular texto (equivalente a .str en pandas)

# ==============================================================================
# 1. LECTURA DE DATOS
# ==============================================================================
# Lee la primera hoja de "5_Base_madre.xlsx" y guarda la tabla en el objeto 'df'
df <- read_excel("Documentos/5_Base_madre.xlsx")

# Nombre oficial del producto de alquiler en la base
alquiler_oficial <- "Alquiler de la vivienda (departamento 2d o 3d)"

# ==============================================================================
# 2. LIMPIEZA BÁSICA Y SEPARACIÓN DE ALQUILERES
# ==============================================================================
# El operador '%>%' (pipe) pasa el resultado de una línea como primer argumento
# de la siguiente (similar a encadenar métodos en pandas).
df_proc <- df %>%
  mutate(
    # Convierte Producto y Unidad a texto y elimina espacios en blanco al inicio/final
    Producto  = str_trim(as.character(Producto)),
    Unidad    = str_trim(as.character(Unidad)),
    # Convierte Precio_Bs a número decimal (numeric / float)
    Precio_Bs = as.numeric(Precio_Bs),
    # Crea una columna auxiliar para agrupar:
    # - Si es alquiler medido en "Mes", queda como "Alquiler de la vivienda (Mes)"
    # - Si es alquiler medido en "Metro cuadrado", queda como "Alquiler de la vivienda (Metro cuadrado)"
    # - En cualquier otro caso (TRUE), conserva el nombre del producto
    Producto_Grupo = case_when(
      Producto == alquiler_oficial & Unidad == "Mes" ~
        "Alquiler de la vivienda (Mes)",
      Producto == alquiler_oficial & Unidad == "Metro cuadrado" ~
        "Alquiler de la vivienda (Metro cuadrado)",
      TRUE ~ Producto
    )
  ) %>%
  # Conserva solo filas donde exista tanto el grupo/producto como un precio numérico válido
  filter(!is.na(Producto_Grupo), !is.na(Precio_Bs))

# ==============================================================================
# 3. CÁLCULO DE ESTADÍSTICAS POR PRODUCTO / GRUPO
# ==============================================================================
# Agrupa por 'Producto_Grupo' y resume cada grupo.
# Nota: var() en R calcula por defecto la VARIANZA MUESTRAL (denominador n - 1).
resumen <- df_proc %>%
  group_by(Producto_Grupo) %>%
  summarise(
    n        = n(),                          # Cantidad de registros en el grupo
    media    = mean(Precio_Bs, na.rm = TRUE),   # Promedio aritmético
    mediana  = median(Precio_Bs, na.rm = TRUE), # Valor central (percentil 50)
    varianza = var(Precio_Bs, na.rm = TRUE),    # Varianza muestral (s^2)
    .groups  = "drop"                           # Quita la agrupación al terminar
  )

# Muestra la tabla completa en la consola
print(resumen, n = Inf)

# ==============================================================================
# 4. EXPORTAR VARIANZAS ORDENADAS A UN ARCHIVO DE TEXTO (.txt)
# ==============================================================================
# Ordena los productos de mayor a menor varianza muestral (desc(varianza))
varianzas_ordenadas <- resumen %>%
  arrange(desc(varianza))

# Abre una conexión hacia el archivo de texto "varianzas_por_producto.txt"
archivo_txt <- file("R/varianzas_por_producto.txt", open = "wt", encoding = "UTF-8")

# Escribe encabezados y cada fila formateada dentro del archivo .txt
writeLines("VARIANZAS MUESTRALES DE PRECIOS POR PRODUCTO (ORDENADAS DE MAYOR A MENOR)", con = archivo_txt)
writeLines("Nota: Alquiler separado en 'Mes' y 'Metro cuadrado'.", con = archivo_txt)
writeLines(strrep("-", 80), con = archivo_txt)

for (i in seq_len(nrow(varianzas_ordenadas))) {
  fila <- varianzas_ordenadas[i, ]
  linea <- sprintf(
    "%2d. %-52s | n = %4d | Varianza muestral = %12.4f",
    i,
    fila$Producto_Grupo,
    fila$n,
    fila$varianza
  )
  writeLines(linea, con = archivo_txt)
}

# Cierra el archivo para asegurar que todo quede guardado en disco
close(archivo_txt)
cat("\nArchivo 'varianzas_por_producto.txt' generado correctamente.\n")

# ==============================================================================
# 5. GRÁFICO DE BARRAS: MEDIAS DE PRECIOS
# ==============================================================================
# reorder(Producto_Grupo, media) ordena las barras según el valor de la media
g_medias <- ggplot(resumen, aes(x = reorder(Producto_Grupo, media), y = media)) +
  geom_col(fill = "#2C7BB6", width = 0.72) +        # Dibuja las barras
  geom_text(aes(label = sprintf("%.2f", media)), hjust = -0.12, size = 3.2) + # Etiqueta numérica
  coord_flip() +                                    # Invierte ejes para leer mejor los nombres largos
  scale_y_continuous(expand = expansion(mult = c(0, 0.15))) + # Da margen a la derecha para el texto
  labs(
    title    = "Media de Precios por Producto",
    subtitle = "Alquiler separado por Mes y Metro cuadrado",
    x        = NULL,
    y        = "Precio medio (Bs)"
  ) +
  theme_minimal(base_size = 11)

print(g_medias)
ggsave("R/01_barras_medias.png", g_medias, width = 11, height = 7, dpi = 300)

# ==============================================================================
# 6. GRÁFICO DE BARRAS: MEDIANAS DE PRECIOS
# ==============================================================================
g_medianas <- ggplot(resumen, aes(x = reorder(Producto_Grupo, mediana), y = mediana)) +
  geom_col(fill = "#1A9641", width = 0.72) +
  geom_text(aes(label = sprintf("%.2f", mediana)), hjust = -0.12, size = 3.2) +
  coord_flip() +
  scale_y_continuous(expand = expansion(mult = c(0, 0.15))) +
  labs(
    title    = "Mediana de Precios por Producto",
    subtitle = "Alquiler separado por Mes y Metro cuadrado",
    x        = NULL,
    y        = "Precio mediano (Bs)"
  ) +
  theme_minimal(base_size = 11)

print(g_medianas)
ggsave("R/02_barras_medianas.png", g_medianas, width = 11, height = 7, dpi = 300)

# ==============================================================================
# 7. BOXPLOTS INDIVIDUALES POR CADA PRODUCTO / GRUPO
# ==============================================================================
# Crea la carpeta 'boxplots_productos' si todavía no existe
dir.create("R/boxplots_productos", showWarnings = FALSE)

# Recorre cada producto/grupo único y guarda su boxplot como imagen PNG
for (prod in sort(unique(df_proc$Producto_Grupo))) {
  sub_df <- df_proc %>% filter(Producto_Grupo == prod)
  unidades_texto <- paste(unique(sub_df$Unidad), collapse = ", ")

  g_box <- ggplot(sub_df, aes(x = Producto_Grupo, y = Precio_Bs)) +
    geom_boxplot(fill = "#FDAE61", color = "#333333", width = 0.35, outlier.color = "#D7191C") +
    geom_jitter(width = 0.08, alpha = 0.45, size = 1.8, color = "#2B5C8F") + # Puntos individuales
    labs(
      title    = paste("Boxplot de Precios:", prod),
      subtitle = paste0("Unidad: ", unidades_texto, " | n = ", nrow(sub_df)),
      x        = NULL,
      y        = "Precio (Bs)"
    ) +
    theme_minimal(base_size = 12) +
    theme(axis.text.x = element_blank(), axis.ticks.x = element_blank())

  print(g_box)

  # Limpia el nombre del producto para usarlo como nombre de archivo seguro
  nombre_archivo <- prod %>%
    str_replace_all("[^[:alnum:]]+", "_") %>%
    str_replace_all("^_|_$", "")

  ggsave(
    filename = file.path("R/boxplots_productos", paste0("boxplot_", nombre_archivo, ".png")),
    plot     = g_box,
    width    = 6.5,
    height   = 5,
    dpi      = 300
  )
}

# ==============================================================================
# 8. HISTOGRAMA DEL PRODUCTO CON MAYOR VARIANZA (SIN ALQUILERES) — STURGES
# ==============================================================================
# Excluye ambos grupos de alquiler y toma el producto con mayor varianza muestral
prod_mayor_var <- resumen %>%
  filter(!str_starts(Producto_Grupo, "Alquiler de la vivienda")) %>%
  slice_max(order_by = varianza, n = 1, with_ties = FALSE)

nombre_mayor_var <- prod_mayor_var$Producto_Grupo[1]
valor_mayor_var  <- prod_mayor_var$varianza[1]

df_hist_var <- df_proc %>% filter(Producto_Grupo == nombre_mayor_var)

# Regla de Sturges: k = ceil(1 + log2(n)), mínimo 1 intervalo si n >= 1
n_bins_var <- max(1L, ceiling(log2(nrow(df_hist_var)) + 1))

g_hist_var <- ggplot(df_hist_var, aes(x = Precio_Bs)) +
  geom_histogram(bins = n_bins_var, fill = "#7570B3", color = "white", alpha = 0.9) +
  geom_vline(
    aes(xintercept = mean(Precio_Bs)),
    color     = "#D95F02",
    linetype  = "dashed",
    linewidth = 1
  ) +
  labs(
    title    = paste("Histograma de Precios:", nombre_mayor_var),
    subtitle = sprintf(
      "Mayor varianza muestral (sin alquileres) = %.4f | Sturges: %d intervalos (n = %d)",
      valor_mayor_var,
      n_bins_var,
      nrow(df_hist_var)
    ),
    x = "Precio (Bs)",
    y = "Frecuencia"
  ) +
  theme_minimal(base_size = 12)

print(g_hist_var)
ggsave("R/04_histograma_mayor_varianza.png", g_hist_var, width = 8, height = 5, dpi = 300)

# ==============================================================================
# 9. HISTOGRAMA ESPECÍFICO DE "ALMUERZO" — STURGES
# ==============================================================================
df_almuerzo <- df_proc %>% filter(Producto_Grupo == "Almuerzo")

if (nrow(df_almuerzo) > 0) {
  # Aplica la regla de Sturges a los datos de "Almuerzo"
  n_bins_almuerzo <- max(1L, ceiling(log2(nrow(df_almuerzo)) + 1))
  var_almuerzo    <- var(df_almuerzo$Precio_Bs, na.rm = TRUE)

  g_hist_almuerzo <- ggplot(df_almuerzo, aes(x = Precio_Bs)) +
    geom_histogram(bins = n_bins_almuerzo, fill = "#E7298A", color = "white", alpha = 0.9) +
    geom_vline(
      aes(xintercept = mean(Precio_Bs)),
      color     = "#1B9E77",
      linetype  = "dashed",
      linewidth = 1
    ) +
    labs(
      title    = "Histograma de Precios: Almuerzo",
      subtitle = sprintf(
        "Varianza muestral = %.4f | Media = %.2f Bs | Sturges: %d intervalos (n = %d)",
        var_almuerzo,
        mean(df_almuerzo$Precio_Bs),
        n_bins_almuerzo,
        nrow(df_almuerzo)
      ),
      x = "Precio (Bs)",
      y = "Frecuencia"
    ) +
    theme_minimal(base_size = 12)

  print(g_hist_almuerzo)
  ggsave("R/05_histograma_almuerzo.png", g_hist_almuerzo, width = 8, height = 5, dpi = 300)
} else {
  warning("No se encontraron registros válidos para 'Almuerzo'.")
}