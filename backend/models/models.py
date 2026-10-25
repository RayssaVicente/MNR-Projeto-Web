from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from database.database import Base
from datetime import datetime

# =========================
# TABELA RESPONSÁVEIS
# =========================

<<<<<<< HEAD

from sqlalchemy.orm import relationship

class Responsavel(Base):
    __tablename__ = "responsaveis"
    id = Column(Integer, primary_key=True, index=True)
=======
class Responsavel(Base):
    __tablename__ = "responsaveis"

    id = Column(Integer, primary_key=True, index=True)

>>>>>>> 43a516fd899629440d4fea43ef70691660a61c2b
    nome = Column(String)
    telefone = Column(String)
    email = Column(String)
    parentesco = Column(String)

<<<<<<< HEAD
class Aluno(Base):
    __tablename__ = "alunos"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String)
    turma = Column(String)
    foto = Column(String)
    
    # ESTA LINHA PRECISA EXISTIR AQUI:
    digital_id = Column(Integer, unique=True) 
    
    responsavel_id = Column(Integer, ForeignKey("responsaveis.id"))
    responsavel = relationship("Responsavel")

=======
>>>>>>> 43a516fd899629440d4fea43ef70691660a61c2b
# =========================
# TABELA ALUNOS
# =========================

<<<<<<< HEAD
# class Aluno(Base):
#     __tablename__ = "alunos"

#     id = Column(Integer, primary_key=True, index=True)

#     nome = Column(String)
#     turma = Column(String)

#     foto = Column(String)

#     digital_id = Column(Integer, unique=True)

#     responsavel_id = Column(
#         Integer,
#         ForeignKey("responsaveis.id")
#     )
=======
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
>>>>>>> 43a516fd899629440d4fea43ef70691660a61c2b

# =========================
# TABELA PRESENÇAS
# =========================

<<<<<<< HEAD
# class Presenca(Base):
#     __tablename__ = "presencas"

#     id = Column(Integer, primary_key=True, index=True)

#     aluno_id = Column(
#         Integer,
#         ForeignKey("alunos.id")
#     )

#     horario = Column(
#         DateTime,
#         default=datetime.utcnow
#     )

#     tipo = Column(String)
=======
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
>>>>>>> 43a516fd899629440d4fea43ef70691660a61c2b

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

<<<<<<< HEAD
    ultima_conexao = Column(DateTime)

# =========================

# No seu arquivo models/models.py
# =========================
# TABELA PRESENÇAS
# =========================

class Presenca(Base):
    __tablename__ = "presencas"
    __table_args__ = {'extend_existing': True} 
    
    id = Column(Integer, primary_key=True, index=True)
    aluno_id = Column(Integer, ForeignKey("alunos.id"))
    horario = Column(String) #
    tipo = Column(String)
    data = Column(String)
    
=======
    ultima_conexao = Column(DateTime)
>>>>>>> 43a516fd899629440d4fea43ef70691660a61c2b
