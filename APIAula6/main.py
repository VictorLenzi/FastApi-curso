from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
import models
import schemas
from APIAula7.database import SessionLocal, engine

# Cria as tabelas no PostgreSQL(Caso nao exista)
models.Base.metadata.create_all(bind=engine)

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Endpoints para estudantes
@app.post(
    '/estudantes/', 
    response_model=schemas.EstudanteResponse)

def create_student(
        student: schemas.EstudanteCreate,
        db: Session = Depends(get_db)):
    
    db_student = models.Estudante(**student.model_dump())
    db.add(db_student)
    db.commit()
    db.refresh(db_student)

    return db_student

# Endpoint para listar todos os estudantes
@app.get(
    '/estudantes/', 
    response_model=List[schemas.EstudanteResponse]
    )

def read_students(db: Session = Depends(get_db)):
    students = db.query(models.Estudante).all()
    return students

# Endpoint para obter um estudante específico por ID
@app.get(
    '/estudantes/{student_id}', 
    response_model=schemas.EstudanteResponse
    )

def read_student(student_id: int, db: Session = Depends(get_db)):
    student = db.query(models.Estudante).filter(
        models.Estudante.id == student_id).first()
    
    if student is None:
        raise HTTPException(status_code=404, detail="Estudante não encontrado")
    
    return student

# Endpoint para excluir um aluno 
@app.delete(
    '/estudantes/{student_id}', 
    response_model=schemas.EstudanteResponse
    )

def delete_student(student_id: int, db: Session = Depends(get_db)):
    student = db.query(models.Estudante).filter(
        models.Estudante.id == student_id).first()
    
    if student is None:
        raise HTTPException(status_code=404, detail="Estudante não encontrado")
    
    db.delete(student)
    db.commit()
    
    return student

# Endpoints para matrículas
@app.post(
    '/matriculas/',
    response_model=schemas.MatriculaResponse
    )

def create_matricula(
    student: schemas.MatriculaCreate,
    db: Session = Depends(get_db)):

    db_matricula = models.Matricula(**student.model_dump())
    db.add(db_matricula)
    db.commit()
    db.refresh(db_matricula)
    
    return db_matricula

# Endpoint para listar todas as matrículas
@app.get(
    '/matricula/', 
    response_model=List[schemas.MatriculaResponse]
    )

def read_matriculas(db: Session = Depends(get_db)):
    matriculas = db.query(models.Matricula).all()
    return matriculas

# Endpoint para obter uma matrícula específica por ID
@app.get(
    '/matriculas/{matricula_id}', 
    response_model=schemas.MatriculaResponse
    )

def read_matricula(matricula_id: int, db: Session = Depends(get_db)):
    matricula = db.query(models.Matricula).filter(
        models.Matricula.id == matricula_id).first()
    
    if matricula is None:
        raise HTTPException(status_code=404, detail="Matrícula não encontrada")
    
    return matricula

# Endpoint para excluir uma matrícula
@app.delete(
    '/matriculas/{matricula_id}',
    response_model=schemas.MatriculaResponse
    )

def delete_matricula(matricula_id: int, db: Session = Depends(get_db)):
    matricula = db.query(models.Matricula).filter(
        models.Matricula.id == matricula_id).first()
    
    if matricula is None:
        raise HTTPException(status_code=404, detail="Matrícula não encontrada")
    
    db.delete(matricula)
    db.commit()
    
    return matricula
