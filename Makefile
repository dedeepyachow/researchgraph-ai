VENV ?= .venv-dev
PYTHON ?= python3.11
PIP := $(VENV)/bin/pip
PY := $(VENV)/bin/python

setup-dev:
	$(PYTHON) -m venv $(VENV)
	$(PIP) install --upgrade pip
	$(PIP) install -r requirements.txt
	$(PIP) install -r requirements-dev.txt

run-dev:
	ENV_FILE=.env.dev $(VENV)/bin/uvicorn backend.app.main:app --reload

test:
	ENV_FILE=.env.test $(VENV)/bin/pytest backend/tests -v

lint:
	$(VENV)/bin/ruff check backend

format:
	$(VENV)/bin/ruff format backend
