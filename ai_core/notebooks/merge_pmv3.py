# ═══════════════════════════════════════════════════════════════════════════════
# PMV3 — CELDAS PARA AGREGAR AL NOTEBOOK EXISTENTE
# ═══════════════════════════════════════════════════════════════════════════════
#
# INSTRUCCIONES PARA AGREGAR AL NOTEBOOK:
#
# Opción 1 (RECOMENDADA): Usar el notebook PMV3_Inmovilidad_RandomForest.ipynb
#   que se creó como archivo separado en la misma carpeta.
#
# Opción 2: Agregar las celdas al notebook existente PMV1y2:
#   1. Abre PMV1y2_FreqCardiaca_SpO2_Completo.ipynb
#   2. Abre PMV3_Inmovilidad_RandomForest.ipynb
#   3. Copia cada celda del PMV3 al final del PMV1y2
#   4. Ejecuta todas las celdas en orden
#
# Opción 3: Copiar programáticamente con este script:
#   Ejecuta este script desde la carpeta notebooks/

import json

# Cargar ambos notebooks
with open('PMV1y2_FreqCardiaca_SpO2_Completo.ipynb', 'r', encoding='utf-8') as f:
    nb_principal = json.load(f)

with open('PMV3_Inmovilidad_RandomForest.ipynb', 'r', encoding='utf-8') as f:
    nb_pmv3 = json.load(f)

# Agregar las celdas del PMV3 al final del notebook principal
nb_principal['cells'].extend(nb_pmv3['cells'])

# Guardar como nuevo archivo combinado
with open('PMV1_2_3_Completo.ipynb', 'w', encoding='utf-8') as f:
    json.dump(nb_principal, f, ensure_ascii=False, indent=1)

print('✅ Notebook combinado creado: PMV1_2_3_Completo.ipynb')
print(f'   Celdas totales: {len(nb_principal["cells"])}')
