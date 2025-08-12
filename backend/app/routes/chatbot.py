from fastapi import APIRouter
from pydantic import BaseModel
from ..ai.report_gen import generate_answer

router = APIRouter()

class Query(BaseModel):
    project_id: str
    question: str

@router.post('/query')
async def query(q: Query):
    answer = generate_answer(q.project_id, q.question)
    return {'answer': answer}
