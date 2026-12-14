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
| 6. Análisis | Pacientes por servicio, sexo, edades y montos por distrito | Pendiente |

La validación con Jenkins se documentará en [la guía de evidencias](EVIDENCIAS.md).
