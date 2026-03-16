# Makefile para gestionar el servidor de desarrollo FastAPI

APP=main:app
HOST=0.0.0.0
PORT=8000

.PHONY: start stop

# Iniciar el servidor en modo recarga (útil para desarrollo)
start:
	python -m uvicorn $(APP) --host $(HOST) --port $(PORT) --reload

# Detener cualquier proceso uvicorn en ejecución para esta app
stop:
	@echo "Deteniendo servidor..."
	@pkill -f "python -m uvicorn .*$(APP)" || true
