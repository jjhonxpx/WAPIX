from fastapi import APIRouter
from banco import banco
from servicos.conversor import converter_vba_para_python

router = APIRouter(prefix="/converter", tags=["Converter"])

@router.post("/")
async def converter_codigo(arquivo_id: str, linguagem_destino: str = "Python", manter_comentarios: bool = True):
    if arquivo_id not in banco:
        return {"erro": "Arquivo não encontrado"}
    
    codigo_original = banco[arquivo_id]["codigo_original"]
    codigo_convertido = converter_vba_para_python(codigo_original, linguagem_destino, manter_comentarios)
    
    banco[arquivo_id].update({
        "codigo_convertido": codigo_convertido,
        "linguagem_destino": linguagem_destino,
        "status": "convertido"
    })
    
    return {
        "arquivo_id": arquivo_id,
        "status": "convertido",
        "codigo_convertido": codigo_convertido
    }
