from fastapi import APIRouter
from banco import banco

router = APIRouter(prefix="/historico", tags=["Histórico"])

@router.get("/")
async def listar_historico():
    return [
        {
            "arquivo_id": fid,
            "linguagem_origem": dados["linguagem_origem"],
            "linguagem_destino": dados.get("linguagem_destino"),
            "status": dados["status"]
        }
        for fid, dados in banco.items()
    ]
