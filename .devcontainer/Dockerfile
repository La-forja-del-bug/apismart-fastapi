FROM python:3.10-slim

# Instalar dependencias del sistema
RUN apt-get update && apt-get install -y --no-install-recommends \
    make \
    git \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Configurar el directorio de trabajo
WORKDIR /workspace

# Actualizar pip
RUN python -m pip install --upgrade pip setuptools wheel

# Copiar archivo de dependencias
COPY requirements.txt .

# Instalar dependencias de la aplicación
RUN pip install -r requirements.txt

# Instalar herramientas de desarrollo
RUN pip install pylint black mypy

# Crear usuario vscode
RUN useradd -m -s /bin/bash fastapi

# Por defecto, ejecutar bash
CMD ["/bin/bash"]
