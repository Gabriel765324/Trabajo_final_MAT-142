#LOS COMANDOS rm BORRARÁN LAS BASES DE DATOS CREADAS POR ANTERIORES EJECUCIONES DE LOS CÓDIGOS.
rm -rf 0_Base_de_datos*
rm -rf 1_Columnas_innecesarias_quitadas*
rm -rf 2_Nombres_estandarizados*
rm -rf 3_Errores_corregidos*
rm -rf 4_Unidades_unificadas*
rm -rf Base_madre*
python 0_unir_datos.py
python 1_quitar_columnas_innecesarias.py
python 2_estandarizar_valores.py
python 3_corrección_de_errores.py > Fechas_malas.txt
echo "$(cat Fechas_malas.txt | grep -c 'No, ') cotizaciones no se hicieron en las fechas permitidas. Estos no son todos los borrados, pero sí es la mayor fuente de borrados."
python 4_unificación_de_unidades.py
python 5_borrado_de_extremos.py