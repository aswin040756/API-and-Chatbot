from pydantic import BaseModel, Field
class ChatRequest(BaseModel):
    session_id: str = Field(min_length=1)
    message: str = Field(min_length=1, max_length=1000)
class ChatResponse(BaseModel):
    reply: str
    history: list[str]
class Student(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    marks: float = Field(ge=0, le=100)