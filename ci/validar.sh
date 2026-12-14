#!/bin/sh
set -eu
export LC_ALL=C
echo "SaludDigital_2026 | Revision $(git rev-parse --short HEAD)"
case "$1" in
1)
  for folder in ci data database git reports scripts; do test -d "$folder"; done
  test "$(find scripts -name '*.ipynb' | wc -l)" -eq 6
  test -z "$(git ls-files .env)"
  echo "OK | 6 carpetas, 6 notebooks y .env excluido del repositorio" ;;
2)
  test "$(head -1 data/base.csv | tr -d '\r')" = 'id_paciente,nombre,edad,sexo,distrito,servicio,fecha_atencion,monto'
  test "$(head -1 data/base.csv)" = "$(head -1 data/pacientes.csv)"
  echo "OK | Los 8 campos de pacientes coinciden con el esquema base" ;;
3)
  awk -F, 'NR>1{if(NF!=8)exit 1; if(++seen[$0]>1)d++; if($5=="" || $6=="NA")n++} END{print "Filas:",NR-1,"Duplicados:",d,"Incompletas:",n; if(NR!=100001 || d!=1000 || !n)exit 1}' data/pacientes.csv
  echo "OK | Datos simulados y casos de limpieza presentes" ;;
4)
  awk -F, 'NR>1{if(NF!=8 || seen[$1]++ || $3<0 || $3>120 || $8<0 || $7!~/^2026-[0-9][0-9]-[0-9][0-9]$/)exit 1; for(i=1;i<=8;i++)if($i=="" || $i=="NA")exit 1} END{if(NR!=98701)exit 1}' database/pacientes_clean.csv
  echo "OK | 98700 pacientes unicos. Sin nulos, edades ni montos fuera de rango" ;;
5)
  test "$(find reports -name '*.png' | wc -l)" -eq 4
  for f in reports/*.png; do
    test "$(od -An -tx1 -N8 "$f" | tr -d ' \n')" = '89504e470d0a1a0a'
    test "$(wc -c < "$f")" -gt 10000
    echo "PNG verificado: $f"
  done
  echo "OK | 4 reportes exportados" ;;
*) exit 2 ;;
esac
