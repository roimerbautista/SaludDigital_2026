"""Ejecuta los notebooks de SaludDigital sin modificar los archivos .ipynb."""

import argparse
import sys
from pathlib import Path
from time import perf_counter

import nbformat
from dotenv import dotenv_values
from nbclient import NotebookClient
from nbclient.exceptions import CellExecutionError

RAIZ = Path(__file__).resolve().parent
FASES = (
    "1_Crear_Carpetas.ipynb",
    "2_Crear_Estructura.ipynb",
    "3_Generar_Data_Turismo.ipynb",
    "4_Proceso_ETL.ipynb",
    "5_Loading_MongoDB.ipynb",
    "6_Reportes.ipynb",
)


def ejecutar(ruta: Path) -> None:
    notebook = nbformat.read(ruta, as_version=4)
    cliente = NotebookClient(notebook, kernel_name="python3", timeout=600)
    cliente.execute(cwd=str(ruta.parent))
    for celda in notebook.cells:
        for salida in celda.get("outputs", []):
            if salida.output_type == "stream" and salida.name == "stdout":
                print(salida.text.rstrip())


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--desde", type=int, choices=range(1, 7), default=1,
                        help="Primera fase a ejecutar. Reutiliza los archivos previos.")
    parser.add_argument("--sin-mongo", action="store_true",
                        help="Omite la carga y las consultas de la fase 5.")
    args = parser.parse_args()
    plan = [(i, RAIZ / "scripts" / nombre) for i, nombre in enumerate(FASES, 1)
            if i >= args.desde and not (i == 5 and args.sin_mongo)]
    for _, ruta in plan:
        if not ruta.is_file():
            parser.error(f"Falta el notebook {ruta.name}")

    if args.desde <= 5 and not args.sin_mongo:
        config = dotenv_values(RAIZ / ".env", interpolate=False)
        destino = config.get("MONGODB_DESTINO")
        if destino not in ("local", "atlas"):
            parser.error("Configura MONGODB_DESTINO en .env o usa --sin-mongo.")
        uri = "MONGODB_URI_ATLAS" if destino == "atlas" else "MONGODB_URI"
        for clave in (uri, "MONGODB_NAME", "MONGODB_COLLECTION"):
            if not config.get(clave):
                parser.error(f"Falta {clave} en .env")
        print(f"MongoDB: {destino}")

    inicio = perf_counter()
    for numero, ruta in plan:
        print(f"\n[{numero}/6] {ruta.stem}", flush=True)
        try:
            ejecutar(ruta)
        except Exception as error:
            # Las trazas de conexión pueden contener credenciales.
            causa = error.ename if isinstance(error, CellExecutionError) else type(error).__name__
            print(f"Error en {ruta.name} ({causa}). Revisa el notebook y sus entradas. "
                  f"Para reanudar, usa --desde {numero}.", file=sys.stderr)
            return 1
    print(f"\n{len(plan)} fases completadas en {perf_counter() - inicio:.1f} s.")
    print(f"Reportes: {RAIZ / 'reports'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
