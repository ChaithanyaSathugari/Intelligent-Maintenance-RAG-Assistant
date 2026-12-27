from pathlib import Path

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field


BASE_DIR = Path(__file__).resolve().parent

load_dotenv(BASE_DIR / ".env")

from rag_pipeline import RAGPipeline


app = FastAPI(
    title="Intelligent Maintenance RAG Assistant",
    description="Retrieval Based Maintenance AI Assistant",
    version="1.0"
)

pipeline = RAGPipeline()


class QuestionRequest(BaseModel):

    question: str = Field(
        min_length=3,
        max_length=1000
    )


@app.on_event("startup")
def startup_event():

    print("Starting Maintenance RAG Assistant...")

    pipeline.build_knowledge_base()

    print("Knowledge base ready.")


@app.get("/")
def home():

    return FileResponse(
        BASE_DIR / "static" / "index.html"
    )


@app.post("/ask")
def ask_question(request: QuestionRequest):

    try:

        result = pipeline.ask_question(
            request.question
        )

        return {
            "success": True,
            "question": request.question,
            "answer": result["answer"],
            "category": result["category"],
            "priority": result["priority"],
            "chunks": result["chunks"]
        }

    except Exception as error:

        print("Error:", str(error))

        raise HTTPException(
            status_code=500,
            detail="Unable to process your question."
        )


@app.get("/health")
def health():

    return {
        "status": "running",
        "knowledge_base_ready": pipeline.is_ready
    }


app.mount(
    "/static",
    StaticFiles(directory=BASE_DIR / "static"),
    name="static"
)