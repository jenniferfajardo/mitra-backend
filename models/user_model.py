from typing import Optional
from pydantic import BaseModel

#Modelo de la tabla usuario

class User(BaseModel):
    nombre: str
    apellido:str
    numtelefono:str
    correo:str
    password:str
    estado: Optional[int]=1