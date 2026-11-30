# Compatible con Windows (py) y Linux/macOS (python3)
ifeq ($(OS),Windows_NT)
    PY = py
else
    PY = python3
endif

.PHONY: test benchmark all clean

all: test benchmark

test:
	$(PY) test_lcs.py

benchmark:
	$(PY) benchmark.py

clean:
	$(PY) -c "import shutil; shutil.rmtree('__pycache__', ignore_errors=True)"