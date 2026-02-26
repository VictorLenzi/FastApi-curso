from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
import models, schemas
from database import SessionLocal, engine
from typing import List
from sqlalchemy.orm import joinedload

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post('/estudantes/', response_model=schemas.Estudante)
def create_estudante(
        estudante: schemas.EstudanteCreate, 
        db: Session = Depends(get_db)
    ):
    db_estudante = models.Estudante(
        nome=estudante.nome,
        perfil=models.Perfil(**estudante.perfil.model_dump())
    )
    db.add(db_estudante)
    db.commit()
    db.refresh(db_estudante)
    return db_estudante

@app.get('/estudantes/', response_model=List[schemas.Estudante])
def read_estudantes(db: Session = Depends(get_db)):
    estudantes = db.query(models.Estudante).options(joinedload(models.Estudante.perfil)).all()
    return estudantes

# Rota para obter um estudante específico por ID, incluindo o perfil
@app.get('/estudantes/{estudante_id}', response_model=schemas.Estudante)
def read_estudante(estudante_id: int, db: Session = Depends(get_db)):
    estudante = db.query(models.Estudante).options(joinedload(models.Estudante.perfil)).filter(models.Estudante.id == estudante_id).first()
    if estudante is None:
        raise HTTPException(status_code=404, detail="Estudante não encontrado")
    return estudante

# Rota para deletar um estudante por ID
@app.delete('/estudantes/{estudante_id}')
def delete_estudante(estudante_id: int, db: Session = Depends(get_db)):
    estudante = db.query(models.Estudante).filter(models.Estudante.id == estudante_id).first()
    if estudante is None:
        raise HTTPException(status_code=404, detail="Estudante não encontrado")
    db.delete(estudante)
    db.commit()
    return {"detail": "Estudante deletado com sucesso"}

# Rota para adicionar uma disciplina
@app.post('/disciplinas/', response_model=schemas.Disciplina)
def create_disciplina(
        disciplina: schemas.DisciplinaCreate,
      db: Session = Depends(get_db)
    ):
    db_disciplina = models.Disciplina(nome=disciplina.nome)
    db.add(db_disciplina)
    db.commit()
    db.refresh(db_disciplina)
    return db_disciplina

# Rotina para adicionar um professor
@app.post('/professores/', response_model=schemas.Professor)
def create_professor(
        professor: schemas.ProfessorCreate, 
        db: Session = Depends(get_db)
    ):
    db_professor = models.Professor(
            nome=professor.nome,
            email=professor.email,
            disciplina_id=professor.disciplina_id
        )
    
    db.add(db_professor)
    db.commit()
    db.refresh(db_professor)
    return db_professor