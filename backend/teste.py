from fastapi import FastAPI
import uvicorn

app = FastAPI()

# Rota para o ESP32 enviar dados (POST é o método correto)
@app.post("/receber-sinal")
def receber_sinal(data: dict):
    # O print vai aparecer no terminal do VS Code
    print(f"Sinal recebido do ESP32: {data}")
    return {"status": "Mensagem recebida com sucesso pelo servidor"}

# Rota para teste via navegador (GET)
@app.get("/testar-envio")
def testar_envio():
    return {"mensagem": "Servidor está online e ouvindo"}

if __name__ == "__main__":
    # 0.0.0.0 permite que outros dispositivos da rede acessem o servidor
    uvicorn.run(app, host="0.0.0.0", port=8000)