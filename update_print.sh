#!/bin/sh
git checkout print
git merge -m 'updated from master' master
cd latex
python buildpdf.py
cd ..
git checkout master
