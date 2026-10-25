from fastapi import FastAPI, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session
<<<<<<< HEAD
from database.database import get_db, SessionLocal, Base, engine 
from models.models import Aluno, Responsavel, Presenca, Notificacao, Dispositivo
import uvicorn
from datetime import date
from fastapi.middleware.cors import CORSMiddleware
import requests
from fastapi import FastAPI, Depends, HTTPException
import re 
from datetime import datetime, date



app = FastAPI()

def enviar_whatsapp(numero, texto):
    # 1. Remove qualquer caractere que não seja número (parênteses, traços, espaços)
    numero_limpo = re.sub(r'\D', '', str(numero))
    
    # 2. Se o número não começar com 55, adiciona o prefixo
    if not numero_limpo.startswith('55'):
        numero_limpo = '55' + numero_limpo
        
    url = "http://localhost:8081/message/sendText/RayssaMNR"
    
    headers = {
        "apikey": "SUA_API_KEY_AQUI",
        "Content-Type": "application/json"
    }
    
    payload = {
        "number": numero_limpo,
        "text": texto,
        "delay": 1200
    }
    
    try:
        response = requests.post(url, json=payload, headers=headers, timeout=10)
        return response.status_code
    except Exception as e:
        print(f"Erro ao enviar WhatsApp: {e}")

# ADICIONE ESTE BLOCO AGORA:
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Permite que qualquer site acesse seu backend
    allow_credentials=True,
    allow_methods=["*"], # Permite POST, GET, OPTIONS, etc.
    allow_headers=["*"],
)

=======
from database.database import get_db, SessionLocal # SessionLocal para rotas sem Depends
from models.models import Aluno
import uvicorn

app = FastAPI()

>>>>>>> 43a516fd899629440d4fea43ef70691660a61c2b
class CadastroSchema(BaseModel):
    nome: str
    finger_id: int

<<<<<<< HEAD
@app.on_event("startup")
def startup():
    Base.metadata.create_all(bind=engine)


# Rota única de cadastro
@app.post("/iniciar-cadastro")
def iniciar_cadastro(data: dict, db: Session = Depends(get_db)):
    # 1. Extrair os dados
    aluno_nome = data.get('nome')
    finger_id = data.get('finger_id')
    resp_data = data.get('responsavel')

    # --- VERIFICAÇÃO ADICIONADA ---
    # Verifica se já existe um aluno com este digital_id
    aluno_existente = db.query(Aluno).filter(Aluno.digital_id == finger_id).first()
    if aluno_existente:
        raise HTTPException(
            status_code=400, 
            detail=f"O ID de digital {finger_id} já está cadastrado para o aluno {aluno_existente.nome}."
        )
    # ------------------------------

    # 2. Criar Responsável
    novo_responsavel = Responsavel(
        nome=resp_data['nome'],
        telefone=resp_data['telefone'],
        parentesco=resp_data['parentesco']
    )
    db.add(novo_responsavel)
    db.flush() 

    # 3. Criar Aluno
    novo_aluno = Aluno(
        nome=aluno_nome,
        digital_id=finger_id,
        responsavel_id=novo_responsavel.id
    )
    db.add(novo_aluno)
    db.commit()

    return {"status": "Aguardando dedo no sensor…"}
=======
# Rota única de cadastro
@app.post("/iniciar-cadastro")
def iniciar_cadastro(dados: CadastroSchema, db: Session = Depends(get_db)):
    novo_aluno = Aluno(nome=dados.nome, digital_id=dados.finger_id)
    db.add(novo_aluno)
    db.commit()
    db.refresh(novo_aluno)
    print(f"Aluno {novo_aluno.nome} cadastrado com digital {novo_aluno.digital_id}")
    return {"status": "Aguardando dedo no sensor"}
>>>>>>> 43a516fd899629440d4fea43ef70691660a61c2b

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

<<<<<<< HEAD
@app.get("/proximo-id")
def proximo_id(db: Session = Depends(get_db)):
    # Busca o maior ID de digital atual no banco
    ultimo_aluno = db.query(Aluno).order_by(Aluno.digital_id.desc()).first()
    proximo = (ultimo_aluno.digital_id + 1) if ultimo_aluno else 1
    return {"proximo_id": proximo}

@app.get("/alunos-ordenados")
def listar_alunos(db: Session = Depends(get_db)):
    # Retorna todos os alunos ordenados pelo nome (A-Z)
    return db.query(Aluno).order_by(Aluno.nome.asc()).all()



@app.post("/registrar-presenca")
def registrar_presenca(data: dict, db: Session = Depends(get_db)):
    finger_id = data.get('finger_id')
    aluno = db.query(Aluno).filter(Aluno.digital_id == finger_id).first()
    
    if not aluno:
        raise HTTPException(status_code=404, detail="Aluno não encontrado")
    
    # Adicione este bloco para evitar duplicidade
    hoje = str(date.today())
    presenca_existente = db.query(Presenca).filter(
        Presenca.aluno_id == aluno.id, 
        Presenca.data == hoje
    ).first()
    
    if presenca_existente:
        return {"status": "Presença já registrada anteriormente hoje"}

    # 2. ACESSE A RELAÇÃO AQUI (CORREÇÃO)
    # Se o Aluno tem um relacionamento chamado 'responsavel' no models.py:
    if aluno.responsavel:
        nome_resp = aluno.responsavel.nome
        tel_resp = aluno.responsavel.telefone
    else:
        # Caso o aluno exista, mas não tenha um responsável vinculado
        return {"error": "Aluno sem responsável cadastrado"}

    horario_formatado = datetime.now().strftime("%H:%M")
    mensagem = f"Olá {nome_resp}, o aluno {aluno.nome} acabou de entrar na escola às {horario_formatado}."

    enviar_whatsapp(tel_resp, mensagem)
    
    return {"status": "Presença registrada e mensagem enviada"}

@app.get("/presencas-hoje")
def listar_presencas_hoje(db: Session = Depends(get_db)):
    hoje = str(date.today())
    # Retorna uma lista apenas com os IDs dos alunos presentes
    presencas = db.query(Presenca.aluno_id).filter(Presenca.data == hoje).all()
    return [p[0] for p in presencas]

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)




=======
if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
>>>>>>> 43a516fd899629440d4fea43ef70691660a61c2b
