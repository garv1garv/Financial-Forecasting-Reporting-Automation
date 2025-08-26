.PHONY: install run test all clean
install:
	python -m venv .venv && . .venv/bin/activate && pip install -U pip && pip install -r requirements.txt
run:
	. .venv/bin/activate && python -m src.main run
test:
	. .venv/bin/activate && pytest -q
all: install test run
clean:
	rm -rf .venv __pycache__ .pytest_cache 