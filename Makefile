# Orquestación con GNU Make (herramienta listada en awesome-sysadmin)

.PHONY: install test run quality docs

install:
	python -m pip install -r requirements.txt

test:
	pytest -q

run:
	python app.py

quality: test

docs:
	type docs\\INSTALACION_Y_USO.md || cat docs/INSTALACION_Y_USO.md