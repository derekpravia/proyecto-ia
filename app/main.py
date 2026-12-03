from fastapi import FastAPI
from app.chunky import chunk_text
from app.embed import get_embedding
from app.store import add_chunk
from app.store import search
from pydantic import BaseModel
from app.generate import generate_answer

class QueryRequest(BaseModel):
    question: str

import os
import uuid

app = FastAPI()

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/ingest")
def ingest():

    total_chunks = 0

    for archivo in os.listdir("data"):

        ruta = os.path.join("data", archivo)

        with open(ruta, "r", encoding="utf-8") as f:
            texto = f.read()

        chunks = chunk_text(texto)

        for chunk in chunks:

            embedding = get_embedding(chunk)

            add_chunk(
                id=str(uuid.uuid4()),
                text=chunk,
                embedding=embedding,
                source=archivo
            )

            total_chunks += 1

    return {
        "message": "Documentos cargados",
        "chunks": total_chunks
        
    }


@app.post("/query")
def query(data: QueryRequest):

    emb = get_embedding(data.question)

    resultados = search(emb)
    for i, doc in enumerate(resultados["documents"][0]):
        print(f"\n===== CHUNK {i} =====")
        print(doc[:300])

    contexto = "\n\n".join(
        resultados["documents"][0]
    )

    print("=== PREGUNTA ===")
    print(data.question)

    print("=== CONTEXTO ===")
    print(contexto[:2000])

    respuesta = generate_answer(
        data.question,
        contexto
    )


    return {
    "question": data.question,
    "answer": respuesta,
    "sources": resultados["metadatas"][0],
    "scores": resultados["distances"][0]
    }