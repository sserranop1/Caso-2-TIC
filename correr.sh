#!/bin/bash

echo "matriz,pagina,marcos,politica,total_accesos,total_fallos" > resultados.csv

for matriz in 8x8 16x16 128x128
do
  for pagina in 64 256 1024
  do
    for marcos in 4 8 16
    do
      for politica in FIFO FIFOModified LRU
      do
        linea=$(java -jar simulador.jar ref_${matriz}_p${pagina}.txt $marcos $politica | tail -n 1)

        total_accesos=$(echo "$linea" | awk '{print $5}')
        total_fallos=$(echo "$linea" | awk '{print $8}')

        echo "$matriz,$pagina,$marcos,$politica,$total_accesos,$total_fallos" >> resultados.csv
      done
    done
  done
done