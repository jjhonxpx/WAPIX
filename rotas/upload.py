from fastapi import APIRouter, UploadFile, File, Form
import uuid
from banco import banco

router = APIRouter(prefix="/upload", tags=["Upload"])

@router.post("/")
async def enviar_arquivo(arquivo: UploadFile = File(...), linguagem: str = Form("VBA")):
    arquivo_id = str(uuid.uuid4())
    conteudo = await arquivo.read()
    
    banco[arquivo_id] = {
        "codigo_original": conteudo.decode("utf-8", errors="ignore"),
        "linguagem_origem": linguagem,
        "status": "enviado"
    }
    
    return {"arquivo_id": arquivo_id, "status": "enviado"}
