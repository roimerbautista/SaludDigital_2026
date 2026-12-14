# SaludDigital 2026

El Centro Médico Bienestar quiere identificar qué servicios atienden a más pacientes y cómo varían los montos por distrito. Este ejercicio utiliza datos simulados. La consigna de Jaime Llanos Bardales plantea generar 100 000 registros, depurarlos y analizarlos con Python y MongoDB.

## Ejecución en VS Code

Abre la raíz del proyecto. Desde PowerShell prepara el entorno con Python 3.12.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
if (!(Test-Path .env)) { Copy-Item .env.example .env }
```

Selecciona el kernel de `.venv` y ejecuta [1_Crear_Carpetas.ipynb](scripts/1_Crear_Carpetas.ipynb). La salida debe confirmar seis carpetas. Puedes repetir la ejecución sin borrar archivos.

## Fases

| Fase | Resultado previsto | Estado |
|---|---|---|
| 1. Estructura | Carpetas para datos, informes, código y evidencias | Verificada |
| 2. Esquema | Ocho columnas en `data/base.csv` | [Verificada](scripts/2_Crear_Estructura.ipynb) |
| 3. Simulación | 100 000 registros en `data/pacientes.csv` | [Verificada](scripts/3_Generar_Data_Turismo.ipynb) |
| 4. ETL | Datos validados en `database/pacientes_clean.csv` | [Verificada](scripts/4_Proceso_ETL.ipynb) |
| 5. MongoDB | Colección `SaludDigital_2026.pacientes` | [Verificada](scripts/5_Loading_MongoDB.ipynb) |
| 6. Análisis | Pacientes por servicio, sexo, edades y montos por distrito | [Verificada](scripts/6_Reportes.ipynb) |

[Ver las seis capturas de GitHub y las cinco validaciones de Jenkins](EVIDENCIAS.md).

## Reproducir el análisis

Ejecuta los seis notebooks en orden. El tercero conserva el nombre de turismo solicitado en la consigna y genera exclusivamente datos sintéticos de salud con semilla 2026. Antes de la quinta fase inicia MongoDB en el puerto 27017. Para Atlas configura la URI privada en `.env` y selecciona `MONGODB_DESTINO=atlas`. La ejecución documentada usa MongoDB local. La sexta fase permite filtrar los gráficos por distrito con el selector del notebook.

## Resultados del conjunto simulado

De 100 000 filas, 1 000 eran copias exactas. Se excluyeron otras 300 por edades, montos o fechas inválidos. Cada uno de los 98 700 pacientes restantes aporta una atención. Conservamos 600 sin distrito y 400 sin servicio como categorías separadas. MongoDB y pandas coincidieron en los conteos por servicio y en los 1 956 casos de odontología en Surco con monto de al menos S/ 200.

| Pacientes por servicio | Distribución por sexo |
|---|---|
| ![Servicios](reports/pacientes_atendidos_por_servicio.png) | ![Sexo](reports/distribución_por_sexo.png) |
| **Edades** | **Monto promedio por distrito** |
| ![Edades](reports/distribución_de_edades.png) | ![Promedios](reports/promedio_de_montos_por_distrito.png) |

Medicina general concentra 30 397 pacientes (30,8 %), seguida de odontología con 20 439. En esta simulación serían las primeras áreas para revisar la disponibilidad de turnos. La mediana de edad es de 48 años y 52 533 registros corresponden al sexo femenino. Entre los distritos identificados, los promedios van de S/ 223,96 en Miraflores a S/ 226,00 en San Isidro. La diferencia de S/ 2,04 es pequeña y proviene de la generación aleatoria. Estos resultados no describen pacientes reales.

## Integración continua

Cinco jobs de Jenkins validan el repositorio en un agente Linux con Git. Al iniciarlo, cada job obtiene la rama main y ejecuta `sh ci/validar.sh N`, con N de 1 a 5, para comprobar estructura, esquema, generación, datos limpios e imágenes. La carga en MongoDB se verifica en el notebook 5 y no necesita credenciales en Jenkins.
