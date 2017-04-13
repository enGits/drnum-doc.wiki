#!/bin/sh
rm -f _main.aux
rm -f _main.bbl
rm -f _main.blg
rm -f _main.log
pdflatex _main
pdflatex _main
bibtex _main
pdflatex _main
pdflatex _main
cp _main.pdf ../DrNUM.pdf
