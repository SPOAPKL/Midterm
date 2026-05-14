from fastapi import FastAPI, HTTPException
from sqlmodel import Session, select

from database import motor_bd, crear_tablas
from models import Cuenta
from security import generar_hash, validar_clave

api = FastAPI()

@api.on_event("startup")
def inicio():

    crear_tablas()

@api.post("/register")
def registrar_usuario(
    usuario: str,
    password: str
):

    with Session(motor_bd) as conexion:

        usuario_existente = conexion.exec(
            select(Cuenta).where(
                Cuenta.nombre_usuario == usuario
            )
        ).first()

        if usuario_existente:

            raise HTTPException(
                status_code=400,
                detail="El usuario ya existe"
            )

        nuevo_hash = generar_hash(password)

        nueva_cuenta = Cuenta(
            nombre_usuario=usuario,
            clave_hash=nuevo_hash
        )

        conexion.add(nueva_cuenta)

        conexion.commit()

        conexion.refresh(nueva_cuenta)

        return {
            "mensaje": "Usuario registrado correctamente",
            "id_usuario": nueva_cuenta.identificador
        }

@api.post("/login")
def iniciar_sesion(
    usuario: str,
    password: str
):

    with Session(motor_bd) as conexion:

        cuenta_encontrada = conexion.exec(
            select(Cuenta).where(
                Cuenta.nombre_usuario == usuario
            )
        ).first()

        if not cuenta_encontrada:

            raise HTTPException(
                status_code=401,
                detail="Credenciales inválidas"
            )

        acceso_valido = validar_clave(
            password,
            cuenta_encontrada.clave_hash
        )

        if not acceso_valido:

            raise HTTPException(
                status_code=401,
                detail="Credenciales inválidas"
            )

        return {
            "mensaje": "Inicio de sesión exitoso"
        }