from pydantic import BaseModel

class Customer(BaseModel):
    id: int | None = None
    first_name: str
    last_name: str
    email: str


class Account(BaseModel):
    id: int
    name: str
    balance: float