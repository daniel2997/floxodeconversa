import os
import uvicorn
from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel
from app.ai import gerar_resposta
from app.config import API_TOKEN

app = FastAPI()


class ManchatRequest(BaseModel):
    subscriber_id: str
    mensagem: str
    etapa: str = "inicio"


@app.post("/responder")
async def responder(body: ManchatRequest, authorization: str = Header("")):
    if authorization != f"Bearer {API_TOKEN}":
        raise HTTPException(status_code=401, detail="Token invalido")

    resultado = await gerar_resposta(body.subscriber_id, body.mensagem, body.etapa)

    # ManyChat espera os campos dentro de um objeto para salvar em Custom Fields
    return {
        "version": "v2",
        "content": {
            "set_field_values": [
                {"field_name": "resposta_ia", "value": resultado["resposta"]},
                {"field_name": "etapa", "value": resultado["etapa"]},
            ]
        }
    }


@app.get("/health")
async def health():
    return {"status": "online"}


if __name__ == "__main__":
    port = int(os.getenv("PORT", "3000"))
    uvicorn.run("app.main:app", host="0.0.0.0", port=port)
