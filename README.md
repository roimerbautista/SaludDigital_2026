<div align="center">
  <img src="assets/salud-digital-banner.svg" alt="Salud Digital 2026 · Centro Médico Bienestar" width="100%">

  <p><strong>¿Qué servicios concentran más atenciones y cómo varían los montos entre distritos?</strong><br>
  Análisis de 100 000 registros simulados con Python, MongoDB y Jenkins.</p>

  <p>
    <img src="https://img.shields.io/badge/Python-3.12-3776AB?style=flat-square&amp;logo=python&amp;logoColor=white" alt="Python 3.12">
    <img src="https://img.shields.io/badge/pandas-150458?style=flat-square&amp;logo=pandas&amp;logoColor=white" alt="pandas">
    <img src="https://img.shields.io/badge/NumPy-013243?style=flat-square&amp;logo=numpy&amp;logoColor=white" alt="NumPy">
    <img src="https://img.shields.io/badge/MongoDB-167D55?style=flat-square&amp;logo=mongodb&amp;logoColor=white" alt="MongoDB">
    <img src="https://img.shields.io/badge/Matplotlib-24559B?style=flat-square" alt="Matplotlib">
    <img src="https://img.shields.io/badge/Jenkins-5%2F5-007D73?style=flat-square&amp;logo=jenkins&amp;logoColor=white" alt="Jenkins · 5 validaciones superadas">
  </p>
</div>

## 🧭 Navegación

[Proyecto](#-sobre-el-proyecto) · [Resultados](#-resultados) · [Flujo y evidencias](#-flujo-de-trabajo) · [ETL](#-calidad-de-los-datos) · [Primeros pasos](#-primeros-pasos) · [Estructura](#-estructura-del-proyecto) · [Jenkins](#-jenkins) · [Autor](#-autor)

## 🏥 Sobre el proyecto

El Centro Médico Bienestar busca identificar los servicios con más demanda y comparar el monto medio de las atenciones por distrito. El proyecto simula el proceso completo, desde la generación de registros con errores hasta la consulta en MongoDB y la visualización interactiva por distrito.

> [!NOTE]
> Todos los datos son ficticios. Cada paciente tiene una sola atención simulada entre el 1 de enero y el 1 de diciembre de 2026. Los montos se generaron al azar.

| Registros de origen | Pacientes válidos | Edad mediana | Monto medio por atención |
|---:|---:|---:|---:|
| 100 000 | 98 700 | 48 años | S/ 224,59 |

## 📊 Resultados

**Medicina general y odontología reúnen el 51,5 % de las atenciones.** Entre ambas suman 50 836 pacientes. Medicina general registra 30 397 atenciones y odontología, 20 439. Para planificar turnos en este escenario, convendría revisar primero la capacidad de estos dos servicios.

![Pacientes por servicio. Medicina general encabeza la distribución con 30 397 pacientes, seguida de odontología con 20 439.](reports/pacientes_atendidos_por_servicio.png)

| Perfil de los pacientes | Distribución de edades |
|---|---|
| [![Sexo femenino 53,2 % y masculino 46,8 %](reports/distribución_por_sexo.png)](reports/distribución_por_sexo.png) | [![Histograma por intervalos de cinco años con mediana de 48 años](reports/distribución_de_edades.png)](reports/distribución_de_edades.png) |
| 52 533 registros de sexo femenino y 46 167 de sexo masculino. | Las edades se simularon entre 0 y 95 años. La línea naranja indica la mediana. |

### Montos por distrito

Los promedios de los seis distritos identificados se encuentran entre **S/ 223,96 en Miraflores** y **S/ 226,00 en San Isidro**. La diferencia es de S/ 2,04 por atención. La categoría «Sin distrito» se muestra por separado y queda fuera de esta comparación.

![Tabla de pacientes y monto medio por distrito, ordenada de mayor a menor promedio](reports/promedio_de_montos_por_distrito.png)

## 🔄 Flujo de trabajo

| Fase | Notebook | Resultado verificable | GitHub |
|---|---|---|---|
| 01 | [Crear carpetas](scripts/1_Crear_Carpetas.ipynb) | Seis directorios de trabajo | [Captura 1](git/1er_commit.png) |
| 02 | [Definir el esquema](scripts/2_Crear_Estructura.ipynb) | [Cabecera con ocho campos](data/base.csv) | [Captura 2](git/2do_commit.png) |
| 03 | [Simular pacientes](scripts/3_Generar_Data_Turismo.ipynb) | 100 000 registros con errores controlados | [Captura 3](git/3er_commit.png) |
| 04 | [Limpiar y validar](scripts/4_Proceso_ETL.ipynb) | 98 700 pacientes únicos | [Captura 4](git/4to_commit.png) |
| 05 | [Cargar y consultar](scripts/5_Loading_MongoDB.ipynb) | Conteos coincidentes en MongoDB y pandas | [Captura 5](git/5to_commit.png) |
| 06 | [Generar reportes](scripts/6_Reportes.ipynb) | Tres gráficos, una tabla y un filtro por distrito | [Captura 6](git/6to_commit.png) |

## 🧹 Calidad de los datos

El [proceso ETL](scripts/4_Proceso_ETL.ipynb) elimina primero las copias exactas. Así, un registro repetido con un valor inválido no se descuenta dos veces.

| Etapa | Regla aplicada | Filas restantes |
|---|---|---:|
| Extracción | Leer el [CSV de origen](data/pacientes.csv) con sus ocho columnas | 100 000 |
| Deduplicación | Eliminar 1 000 copias exactas | 99 000 |
| Normalización | Uniformar distritos e identificar 600 registros sin distrito y 400 sin servicio | 99 000 |
| Validación | Excluir 100 edades inválidas, 100 montos negativos y 100 fechas inexistentes | 98 700 |
| Carga | Verificar que cada identificador sea único y que el total coincida con el [CSV limpio](database/pacientes_clean.csv) | 98 700 |

El esquema conserva `id_paciente` y `nombre` como texto, `edad` como entero, `sexo`, `distrito` y `servicio` como categorías, `fecha_atencion` como fecha y `monto` como importe en soles. Las etiquetas «Sin distrito» y «Sin servicio» permiten conservar las atenciones incompletas sin atribuirles una ubicación o especialidad ficticia.

### Consulta de control en MongoDB Compass

En la colección `SaludDigital_2026.pacientes`, pega este filtro en la pestaña **Documents** y pulsa **Find**.

```json
{
  "distrito": "Surco",
  "servicio": "Odontología",
  "monto": { "$gte": 200 }
}
```

**Resultado esperado: 1 956 pacientes.** El [notebook de carga](scripts/5_Loading_MongoDB.ipynb) contrasta este conteo y los totales por servicio con pandas. El índice único sobre `id_paciente` permite actualizar registros existentes al repetir la carga.

## 🚀 Primeros pasos

**Para explorar los resultados**, abre los [cuatro reportes](reports/) directamente en GitHub. Si quieres filtrar por distrito, prepara el entorno y ejecuta solo el [notebook 6](scripts/6_Reportes.ipynb). Lee el CSV limpio incluido en el repositorio y funciona sin MongoDB. El selector interactivo requiere una sesión activa de Jupyter.

**Para ejecutar el flujo completo**, utiliza Git, Python 3.12, VS Code con las extensiones Python y Jupyter, y una instancia de MongoDB para la fase 5.

### 1. Preparar el entorno en PowerShell

```powershell
git clone https://github.com/roimerbautista/SaludDigital_2026.git
cd SaludDigital_2026
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
if (!(Test-Path .env)) { Copy-Item .env.example .env }
code .
```

En VS Code selecciona el kernel de `.venv`. Ejecuta las celdas de cada notebook en orden. La generación usa la semilla `2026` y vuelve a escribir los CSV de la práctica.

### 2. Configurar MongoDB

La ejecución documentada utilizó **MongoDB local**. El archivo [`.env.example`](.env.example) define el destino, la base y la colección.

| Opción | Configuración en `.env` |
|---|---|
| Local | Conserva `MONGODB_DESTINO=local` y verifica que MongoDB escuche en `127.0.0.1:27017`. |
| Atlas | Define `MONGODB_DESTINO=atlas` y guarda la URI de conexión en `MONGODB_URI_ATLAS`. |

Usa una colección exclusiva para la práctica. El notebook actualiza los identificadores coincidentes y conserva los documentos ajenos al CSV. Mantén las credenciales en `.env`, excluido del control de versiones.

### 3. Ejecutar el orquestador

Desde la raíz del proyecto, ejecuta [main.py](main.py) en PowerShell para completar las seis fases sin abrir los notebooks uno por uno.

```powershell
.\.venv\Scripts\python.exe main.py
```

El programa usa el destino definido en `.env`. Regenera los CSV y los cuatro PNG, muestra los conteos en la terminal y conserva los notebooks y las capturas originales. Para explorar el selector interactivo, abre el notebook 6 en VS Code.

| Opción | Cuándo usarla |
|---|---|
| `main.py --sin-mongo` | Generar datos, limpiarlos y producir reportes sin conexión ni archivo `.env`. |
| `main.py --desde 4` | Repetir el ETL, la carga y los reportes a partir de `data/pacientes.csv`. |
| `main.py --desde 6` | Regenerar solo los reportes a partir de `database/pacientes_clean.csv`. |

Si una fase falla, el programa se detiene. Corrige la causa y añade `--desde N` al comando original, sustituyendo `N` por el número de la fase que falló.

## 📁 Estructura del proyecto

```text
SaludDigital_2026/
├── assets/           Portada del proyecto
├── data/             Esquema y registros simulados
├── database/         CSV limpio para MongoDB y los reportes
├── scripts/          Seis notebooks ejecutables
├── reports/          Tres gráficos y una tabla de promedios
├── git/              Capturas de los seis commits de desarrollo
├── ci/               Validaciones y capturas de Jenkins
├── main.py           Orquestador de los seis notebooks
├── .env.example      Configuración de ejemplo sin credenciales
├── requirements.txt  Dependencias de Python
└── README.md         Guía del proyecto
```

## ⚙ Jenkins

Los cinco trabajos se iniciaron manualmente en Jenkins y finalizaron con **SUCCESS** sobre la [revisión `bbc19be`](https://github.com/roimerbautista/SaludDigital_2026/commit/bbc19be5cca516c2a6ec3f6ce4e38061a16fd9e2). Cada trabajo obtuvo la rama `main` y ejecutó una comprobación del [script de validación](ci/validar.sh) en Linux. La conexión a MongoDB se comprobó por separado en el notebook 5.

| Comando | Control | Consola de Jenkins |
|---|---|---|
| `sh ci/validar.sh 1` | Directorios, notebooks y exclusión de `.env` | [Estructura](ci/job_jenkins1.png) |
| `sh ci/validar.sh 2` | Correspondencia entre el esquema y la cabecera del CSV | [Esquema](ci/job_jenkins2.png) |
| `sh ci/validar.sh 3` | Volumen, duplicados y campos incompletos | [Simulación](ci/job_jenkins3.png) |
| `sh ci/validar.sh 4` | Unicidad, campos obligatorios y rangos de los datos limpios | [ETL](ci/job_jenkins4.png) |
| `sh ci/validar.sh 5` | Cantidad, formato y tamaño de los cuatro PNG | [Reportes](ci/job_jenkins5.png) |

## 👤 Autor

**[Juan Roimer Bautista Huingo](https://github.com/roimerbautista)**

Caso académico de Jaime Llanos Bardales · Big Data · Diciembre de 2026
