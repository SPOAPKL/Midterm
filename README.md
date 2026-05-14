# API de Autenticación Segura

Proyecto desarrollado con FastAPI, SQLModel y SQLite para registrar usuarios e iniciar sesión utilizando contraseñas cifradas con bcrypt.

---

# Tecnologías utilizadas

* Python
* FastAPI
* SQLModel
* SQLite
* bcrypt
* python-dotenv
* Uvicorn

---

# Estructura del proyecto

```text
.
├── main.py
├── database.py
├── models.py
├── security.py
├── .env
├── usuarios.db
└── venv/
```

---

# Explicación de archivos

## main.py

Archivo principal de la API.

Contiene:

* Configuración de FastAPI.
* Endpoints de registro y login.
* Validación de usuarios.
* Conexión con la base de datos.

---

## database.py

Maneja la conexión con SQLite.

Funciones principales:

* Crear el motor de base de datos.
* Crear automáticamente las tablas.

---

## models.py

Define los modelos y tablas.

Incluye:

* Tabla `Cuenta`.
* ID del usuario.
* Nombre de usuario.
* Hash de contraseña.

---

## security.py

Se encarga de la seguridad.

Funciones:

* Generar hash de contraseñas.
* Validar contraseñas.
* Cargar variables de entorno.
* Aplicar pepper para mayor seguridad.

---

## .env

Archivo que almacena variables secretas.

Ejemplo:

```env
PEPPER=MiPepperUltraSecreto2026
```

---

# Instalación del proyecto

## 1. Clonar repositorio

```bash
git clone https://github.com/USUARIO/REPOSITORIO.git
```

---

## 2. Entrar al proyecto

```bash
cd Midterm-Practical
```

---

## 3. Crear entorno virtual

### Windows

```powershell
python -m venv venv
```

---

## 4. Activar entorno virtual

### PowerShell

```powershell
.\venv\Scripts\Activate
```

---

## 5. Instalar dependencias

```bash
pip install fastapi uvicorn sqlmodel bcrypt python-dotenv passlib
```

---

# Ejecutar el proyecto

```bash
uvicorn main:api --reload
```

---

# Acceder a la documentación

Abrir en el navegador:

```text
http://127.0.0.1:8000/docs
```

La documentación interactiva es generada automáticamente por Swagger UI.

---

# Endpoints disponibles

## Registro de usuario

### POST

```text
/register
```

### Parámetros

| Parámetro | Tipo   | Descripción       |
| --------- | ------ | ----------------- |
| usuario   | string | Nombre de usuario |
| password  | string | Contraseña        |

### Respuesta exitosa

```json
{
  "mensaje": "Usuario registrado correctamente",
  "id_usuario": 1
}
```

---

## Inicio de sesión

### POST

```text
/login
```

### Parámetros

| Parámetro | Tipo   | Descripción       |
| --------- | ------ | ----------------- |
| usuario   | string | Nombre de usuario |
| password  | string | Contraseña        |

### Respuesta exitosa

```json
{
  "mensaje": "Inicio de sesión exitoso"
}
```

---

# Seguridad implementada

El proyecto implementa varias medidas de seguridad:

* Contraseñas cifradas con bcrypt.
* Uso de salt automático.
* Uso de pepper mediante variables de entorno.
* Validación segura de contraseñas.
* Usuarios únicos.

---

# Base de datos

Se utiliza SQLite.

La base de datos se genera automáticamente como:

```text
usuarios.db
```

---

# Dependencias principales

| Librería      | Uso                  |
| ------------- | -------------------- |
| FastAPI       | Framework web        |
| SQLModel      | ORM y modelos        |
| bcrypt        | Hash de contraseñas  |
| python-dotenv | Variables de entorno |
| Uvicorn       | Servidor ASGI        |

---

# Autor

Proyecto desarrollado con Python y FastAPI para prácticas de autenticación segura.
