from fastapi import FastAPI, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session
from database.database import get_db, SessionLocal # SessionLocal para rotas sem Depends
from models.models import Aluno
import uvicorn

app = FastAPI()

class CadastroSchema(BaseModel):
    nome: str
    finger_id: int

# Rota única de cadastro
@app.post("/iniciar-cadastro")
def iniciar_cadastro(dados: CadastroSchema, db: Session = Depends(get_db)):
    novo_aluno = Aluno(nome=dados.nome, digital_id=dados.finger_id)
    db.add(novo_aluno)
    db.commit()
    db.refresh(novo_aluno)
    print(f"Aluno {novo_aluno.nome} cadastrado com digital {novo_aluno.digital_id}")
    return {"status": "Aguardando dedo no sensor"}

# Rota de confirmação do ESP32
@app.post("/confirmar-cadastro")
def confirmar_cadastro(dados: dict):
    finger_id = dados.get("finger_id")
    print(f"O ESP32 enviou o ID para confirmação: {finger_id}")
    
    # Como o ESP32 não usa Depends, abrimos a sessão manualmente
    db = SessionLocal()
    aluno = db.query(Aluno).filter(Aluno.digital_id == finger_id).first()
    
    if aluno:
        print(f"Digital do aluno {aluno.nome} confirmada!")
        db.close()
        return {"status": "sucesso"}
    
    db.close()
    return {"error": "Aluno não encontrado no banco"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)