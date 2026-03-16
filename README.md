# ApiSmartFastAPI

Una API REST construida con FastAPI para manejar y consultar códigos de estado HTTP.

## Descripción

Esta aplicación proporciona endpoints para consultar información sobre códigos de estado HTTP, incluyendo un endpoint de prueba, un endpoint de timeout y la posibilidad de crear códigos personalizados.

## Instalación

### Opción 1: Dev Container (Recomendado)

Usa el Dev Container para un entorno consistente con todas las herramientas preconfiguradas:

1. Abre VS Code en la carpeta del proyecto
2. Presiona `Cmd+Shift+P` (Mac) o `Ctrl+Shift+P` (Windows/Linux)
3. Escribe: `Dev Containers: Reopen in Container`
4. ¡Listo!

### Opción 2: Entorno local

1. Clona el repositorio:
   ```bash
   git clone <url-del-repositorio>
   cd apismart-fastapi
   ```

2. Instala las dependencias:
   ```bash
   pip install -r requirements.txt
   ```

## Uso

### Ejecutar el servidor

Para iniciar el servidor en modo desarrollo con recarga automática:
```bash
make start
```

O manualmente:
```bash
python -m uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

El servidor estará disponible en `http://localhost:8000`.

### Documentación de la API

La documentación interactiva de la API está disponible en:
- Swagger UI: `http://localhost:8000/smart-api`

## Endpoints

### GET /smart-api/test
Endpoint de prueba que devuelve un mensaje de bienvenida.
- **Respuesta**: `{"code": 200, "message": "200 OK"}`



## Desarrollo

### Formateo de código
```bash
black .
```

### Linting
```bash
pylint main.py
```

### Detener el servidor
```bash
make stop
```

### Testing
```bash
pytest
```

## Dependencias

- **FastAPI**: Framework web para construir APIs con Python.
- **Uvicorn**: Servidor ASGI para FastAPI.
- **Black**: Formateador de código Python.
- **Pylint**: Herramienta de linting para Python.

## Estructura del Proyecto

```
.
├── main.py              # Aplicación FastAPI
├── requirements.txt     # Dependencias Python
├── Makefile            # Comandos de desarrollo
├── pyproject.toml      # Configuración de herramientas
└── .devcontainer/      # Configuración del Dev Container
    ├── devcontainer.json
    ├── Dockerfile
    └── README.md
```

