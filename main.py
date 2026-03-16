"""
API FastAPI para manejar códigos de estado HTTP.

Esta aplicación proporciona endpoints para consultar información 
sobre códigos de estado HTTP.
"""

import http.client
import asyncio

from fastapi import FastAPI
from pydantic import BaseModel


class Statuscode(BaseModel):
    """Modelo para representar un código de estado HTTP con su mensaje."""

    code: int
    message: str


app = FastAPI(
    docs_url="/smart-api", swagger_ui_parameters={"defaultModelsExpandDepth": -1}
)


@app.get("/smart-api/test", response_model=Statuscode)
def read_test():
    """Endpoint de prueba que devuelve un mensaje de bienvenida."""
    return Statuscode(code=200, message="200 OK")


@app.get("/smart-api/timeout", response_model=Statuscode)
async def timeout_endpoint(timeout: int = 5):
    """Endpoint que espera un tiempo específico y devuelve un mensaje de timeout. 
    Tiempo de espera predeterminado: 5 segundos."""
    await asyncio.sleep(timeout)
    return Statuscode(code=408, message="408 Request Timeout")


@app.get("/smart-api/{status_code}", response_model=Statuscode)
def read_status(status_code: int):
    """Devuelve información sobre un código de estado HTTP dado."""
    return Statuscode(
        code=status_code, message=f"{status_code} {http.client.responses[status_code]}"
    )


@app.post("/smart-api/create", response_model=Statuscode)
def create_statuscode(status_code: Statuscode):
    """Crea un nuevo código de estado HTTP personalizado."""
    return status_code
