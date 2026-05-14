import bcrypt
import os
from dotenv import load_dotenv

load_dotenv()

CLAVE_PEPPER = os.getenv("PEPPER")

def generar_hash(clave_usuario: str) -> str:

    clave_con_pepper = clave_usuario + CLAVE_PEPPER

    salt_generado = bcrypt.gensalt()

    hash_generado = bcrypt.hashpw(
        clave_con_pepper.encode("utf-8"),
        salt_generado
    )

    return hash_generado.decode("utf-8")

def validar_clave(
    clave_usuario: str,
    hash_guardado: str
) -> bool:

    clave_con_pepper = clave_usuario + CLAVE_PEPPER

    return bcrypt.checkpw(
        clave_con_pepper.encode("utf-8"),
        hash_guardado.encode("utf-8")
    )