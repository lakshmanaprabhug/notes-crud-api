from pydantic import BaseModel, Field


class Note(BaseModel):
    title: str = Field(min_length=1)
    content: str


class Message(BaseModel):
    sender: str = Field(min_length=1)
    message: str = Field(min_length=1)
