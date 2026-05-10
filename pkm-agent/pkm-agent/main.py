from fastapi import FastAPI
from pydantic import BaseModel
from agent import KnowledgeAgent

app = FastAPI(
    title="PKM Learning Agent",
    description="轻量级个人知识管理与学习助手",
    version="1.0"
)

agent = KnowledgeAgent()


class NoteRequest(BaseModel):
    title: str
    content: str
    tags: str = ""


class SearchRequest(BaseModel):
    query: str


class PlanRequest(BaseModel):
    topic: str


@app.get("/")
def root():
    return {
        "message": "PKM Learning Agent Running"
    }


@app.post("/notes")
def add_note(request: NoteRequest):
    return agent.add_note(
        request.title,
        request.content,
        request.tags
    )


@app.get("/notes")
def get_notes():
    return agent.get_notes()


@app.delete("/notes/{note_id}")
def delete_note(note_id: int):
    return agent.delete_note(note_id)


@app.post("/search")
def search(request: SearchRequest):
    return agent.semantic_search(request.query)


@app.post("/plan")
def generate_plan(request: PlanRequest):
    return agent.generate_learning_plan(request.topic)
