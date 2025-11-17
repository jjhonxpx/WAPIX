from fastapi import FastAPI
from rotas import upload, converter, resultado, historico

app = FastAPI(title="API Conversão VBA -> Python")

@app.get("/")
async def root():
    return {"message": "API Conversão VBA -> Python"}

# Inclui as rotas
app.include_router(upload.router)
app.include_router(converter.router)
app.include_router(resultado.router)
app.include_router(historico.router)
