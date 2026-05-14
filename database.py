from sqlmodel import SQLModel, create_engine

URL_BASE_DATOS = "sqlite:///usuarios.db"

motor_bd = create_engine(URL_BASE_DATOS, echo=True)

def crear_tablas():
    SQLModel.metadata.create_all(motor_bd)