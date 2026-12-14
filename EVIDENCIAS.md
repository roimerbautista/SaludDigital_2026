# Evidencias de SaludDigital 2026

## GitHub

| Fase | Commit | Captura |
|---|---|---|
| Estructura | [831fc8f](https://github.com/roimerbautista/SaludDigital_2026/commit/831fc8f13f284c2409ed4924344f8d042e7861d0) | [Ver captura](git/1er_commit.png) |
| Esquema | [01e74bb](https://github.com/roimerbautista/SaludDigital_2026/commit/01e74bb221e70de850e881e4a8a8348f72679bdb) | [Ver captura](git/2do_commit.png) |
| Simulación | [e28a225](https://github.com/roimerbautista/SaludDigital_2026/commit/e28a2255651518466e9aa2453f8f75458f89a385) | [Ver captura](git/3er_commit.png) |
| Limpieza | [03208e1](https://github.com/roimerbautista/SaludDigital_2026/commit/03208e1a226f6932bcd8a2e67261168c397388a0) | [Ver captura](git/4to_commit.png) |
| Carga en MongoDB | [cab8229](https://github.com/roimerbautista/SaludDigital_2026/commit/cab8229a0f37825f5f907a1dfb6329408c309f21) | [Ver captura](git/5to_commit.png) |
| Reportes | [bbc19be](https://github.com/roimerbautista/SaludDigital_2026/commit/bbc19be5cca516c2a6ec3f6ce4e38061a16fd9e2) | [Ver captura](git/6to_commit.png) |

## Jenkins

Los cinco jobs se ejecutaron manualmente desde Jenkins sobre la revisión `bbc19be` de la rama principal. Cada captura incluye la consola del primer build y el resultado final.

| Validación | Resultado | Consola |
|---|---|---|
| Estructura y exclusión del archivo privado | SUCCESS | [Job 1 · ejecución 1](ci/job_jenkins1.png) |
| Columnas del CSV | SUCCESS | [Job 2 · ejecución 1](ci/job_jenkins2.png) |
| Volumen y duplicados de la simulación | SUCCESS | [Job 3 · ejecución 1](ci/job_jenkins3.png) |
| Unicidad y limpieza | SUCCESS | [Job 4 · ejecución 1](ci/job_jenkins4.png) |
| Formato de los cuatro PNG | SUCCESS | [Job 5 · ejecución 1](ci/job_jenkins5.png) |
