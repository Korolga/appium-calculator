VENV=.venv
PY=$(VENV)/bin/python
PIP=$(VENV)/bin/pip
PYTEST=$(VENV)/bin/pytest


.PHONY: venv install test


venv:
python3 -m venv $(VENV)
. $(VENV)/bin/activate


install: venv
$(PIP) install -r requirements.txt


server:
appium


test:
$(PYTEST) -q


add:
$(PYTEST) -q tests/test_addition.py


mul:
$(PYTEST) -q tests/test_multiplication.py