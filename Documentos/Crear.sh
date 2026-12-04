#LOS COMANDOS rm BORRARÁN LAS BASES DE DATOS CREADAS POR ANTERIORES EJECUCIONES DE LOS CÓDIGOS.
rm -rf 0_B*
rm -rf 1_C*
rm -rf 2_N*
rm -rf 3_E*
rm -rf 4_U*
rm -rf 5_B*
rm -rf Base_madre*
python 0_unir_datos.py
python 1_quitar_columnas_innecesarias.py
python 2_estandarizar_valores.py
python 3_corrección_de_errores_y_asignaci_n_de_folio.py
python 4_unificación_de_unidades.py