from fastapi import APIRouter
from schemas import Student
router = APIRouter(prefix="/students", tags=["Students"])
@router.post("/", response_model=Student, status_code=201)
async def add_student(student: Student):
    return student