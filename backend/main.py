from fastapi import FastAPI, Depends, HTTPException, UploadFile, File
from sqlalchemy.ext.asyncio import AsyncSession
from backend.database.session import get_db
from backend.rag.retriever import search_documents
from backend.rag.llm import generate_response
from backend.auth.auth import get_current_user
from backend.storage.minio import upload_file

app = FastAPI()

@app.post("/api/query")
async def query_rag(query: str, user=Depends(get_current_user)):
    context = search_documents(query)
    response = generate_response("^n".join([c["text"] for c in context]), query)
    return {"response": response}

@app.post("/api/upload")
async def upload_document(file: UploadFile = File(...), user=Depends(get_current_user)):
    # Анонимизация (если внутренний)
    # Загрузка в MinIO
    object_name = upload_file(file.file, object_name=file.filename)
    # Индексация в Qdrant
    # Сохранение в PostgreSQL
    return {"message": "Файл загружен", "key": object_name}
