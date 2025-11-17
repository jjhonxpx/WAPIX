from fastapi import APIRouter
from banco import banco

router = APIRouter(prefix="/resultado", tags=["Resultado"])

@router.get("/{arquivo_id}")
async def obter_resultado(arquivo_id: str):
    if arquivo_id not in banco:
        return {"erro": "Arquivo não encontrado"}
    
    return {
        "arquivo_id": arquivo_id,
        "status": banco[arquivo_id]["status"],
        "codigo_convertido": banco[arquivo_id].get("codigo_convertido", None)
    }
