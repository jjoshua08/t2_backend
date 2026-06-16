from sqlalchemy import Column, Integer, String, Float
from app.database import Base

class Funcionario(Base):
    __tablename__ = "funcionarios"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String, index=True, nullable=False)
    cargo = Column(String, nullable=False)
    salario = Column(Float, nullable=False)
    departamento = Column(String, nullable=False)