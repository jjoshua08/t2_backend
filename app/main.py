from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app import models, schemas
from app.database import engine, get_db

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="API Departamento Pessoal", version="1.0.0")

@app.post("/funcionarios/", response_model=schemas.FuncionarioResponse, status_code=status.HTTP_201_CREATED)
def criar_funcionario(funcionario: schemas.FuncionarioCreate, db: Session = Depends(get_db)):
    db_funcionario = models.Funcionario(**funcionario.model_dump())
    db.add(db_funcionario)
    db.commit()
    db.refresh(db_funcionario)
    return db_funcionario

@app.get("/funcionarios/", response_model=List[schemas.FuncionarioResponse])
def listar_funcionarios(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return db.query(models.Funcionario).offset(skip).limit(limit).all()

@app.get("/funcionarios/{funcionario_id}", response_model=schemas.FuncionarioResponse)
def buscar_funcionario(funcionario_id: int, db: Session = Depends(get_db)):
    funcionario = db.query(models.Funcionario).filter(models.Funcionario.id == funcionario_id).first()
    if not funcionario:
        raise HTTPException(status_code=404, detail="Funcionário não encontrado")
    return funcionario

@app.put("/funcionarios/{funcionario_id}", response_model=schemas.FuncionarioResponse)
def atualizar_funcionario(funcionario_id: int, funcionario_atualizado: schemas.FuncionarioCreate, db: Session = Depends(get_db)):
    db_funcionario = db.query(models.Funcionario).filter(models.Funcionario.id == funcionario_id).first()
    if not db_funcionario:
        raise HTTPException(status_code=404, detail="Funcionário não encontrado")
    
    for key, value in funcionario_atualizado.model_dump().items():
        setattr(db_funcionario, key, value)
    
    db.commit()
    db.refresh(db_funcionario)
    return db_funcionario

@app.delete("/funcionarios/{funcionario_id}", status_code=status.HTTP_204_NO_CONTENT)
def deletar_funcionario(funcionario_id: int, db: Session = Depends(get_db)):
    db_funcionario = db.query(models.Funcionario).filter(models.Funcionario.id == funcionario_id).first()
    if not db_funcionario:
        raise HTTPException(status_code=404, detail="Funcionário não encontrado")
    
    db.delete(db_funcionario)
    db.commit()
    return None