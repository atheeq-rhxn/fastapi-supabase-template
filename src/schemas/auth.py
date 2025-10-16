from pydantic import BaseModel


# Shared properties
class Token(BaseModel):
    access_token: str | None = None
    refresh_token: str | None = None


# Properties to receive via API on creation
class UserCreate(BaseModel):
    email: str
    password: str


# Properties to receive via API on update
class UserUpdate(BaseModel):
    email: str | None = None
    password: str | None = None


# Properties to return to client via API
class UserRead(BaseModel):
    id: str
    email: str
    access_token: str | None = None