from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from database.database import Base
from datetime import datetime

# =========================
# TABELA RESPONSÁVEIS
# =========================

class Responsavel(Base):
    __tablename__ = "responsaveis"

    id = Column(Integer, primary_key=True, index=True)

    nome = Column(String)
    telefone = Column(String)
    email = Column(String)
    parentesco = Column(String)

# =========================
# TABELA ALUNOS
# =========================

class Aluno(Base):
    __tablename__ = "alunos"

    id = Column(Integer, primary_key=True, index=True)

    nome = Column(String)
    turma = Column(String)

    foto = Column(String)

    digital_id = Column(Integer, unique=True)

    responsavel_id = Column(
        Integer,
        ForeignKey("responsaveis.id")
    )

# =========================
# TABELA PRESENÇAS
# =========================

class Presenca(Base):
    __tablename__ = "presencas"

    id = Column(Integer, primary_key=True, index=True)

    aluno_id = Column(
        Integer,
        ForeignKey("alunos.id")
    )

    horario = Column(
        DateTime,
        default=datetime.utcnow
    )

    tipo = Column(String)

# =========================
# TABELA NOTIFICAÇÕES
# =========================

class Notificacao(Base):
    __tablename__ = "notificacoes"

    id = Column(Integer, primary_key=True, index=True)

    aluno_id = Column(
        Integer,
        ForeignKey("alunos.id")
    )

    responsavel_id = Column(
        Integer,
        ForeignKey("responsaveis.id")
    )

    mensagem = Column(String)

    status = Column(String)

    data_envio = Column(
        DateTime,
        default=datetime.utcnow
    )

# =========================
# TABELA DISPOSITIVOS
# =========================

class Dispositivo(Base):
    __tablename__ = "dispositivos"

    id = Column(Integer, primary_key=True, index=True)

    nome = Column(String)

    ip = Column(String)

    status = Column(String)

    ultima_conexao = Column(DateTime)