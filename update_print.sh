#!/bin/sh
git checkout print
cd latex
python buildpdf.py
cd ..
git checkout master
