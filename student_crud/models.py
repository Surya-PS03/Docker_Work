from pydantic import BaseModel

class Student(BaseModel):
    name: str
    branch: str