from typing import Optional
from sqlmodel import SQLModel, Field

class Cuenta(SQLModel, table=True):
    identificador: Optional[int] = Field(default=None, primary_key=True)
    nombre_usuario: str = Field(index=True, unique=True)
    clave_hash: str