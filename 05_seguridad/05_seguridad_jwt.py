from datetime import datetime, timedelta, timezone
from typing import Annotated
import jwt                                                                        # Libreria para leer y crear tokens
from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm      # Herramientas de FastAPI para manejar OAuth2.
from jwt.exceptions import InvalidTokenError                                      # Excepcion para tokens invalidos
from passlib.context import CryptContext                                          # Libreria para hashear contraseñas
from pydantic import BaseModel

from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    SECRET_KEY: str
    ALGORITHM: str
    ACCESS_TOKEN_EXPIRE_MINUTES: int
    
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8"
     )

settings = Settings()

SECRET_KEY = settings.SECRET_KEY
ALGORITHM = settings.ALGORITHM
ACCESS_TOKEN_EXPIRE_MINUTES = settings.ACCESS_TOKEN_EXPIRE_MINUTES

#HASHEO DE PASSWORD
# schemes=["bcrypt"] indica que usaremos bcrypt para hashear las contraseñas
# bycrypt es un algoritmo de hasheo que es seguro y resistente a ataques de fuerza bruta
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# verify_password es una funcion que toma una contraseña en texto plano y una contraseña hasheada y verifica si son iguales
def verify_password(plain_password: str, hashed_password: str):
    return pwd_context.verify(plain_password, hashed_password)

# get_password_hash es una funcion que toma una contraseña en texto plano y la hashea
def get_password_hash(password: str):
    return pwd_context.hash(password)

#FAKE DB
fake_users_db = {
    "johndoe": {
        "username": "johndoe",
        "full_name": "John Doe",
        "email": "johndoe@example.com",
        "hashed_password": get_password_hash("secret"),
        "disabled": False,
    },
    "alice": {
        "username": "alice",
        "full_name": "Alice Wonderland",
        "email": "alice@example.com",
        "hashed_password": get_password_hash("secret2"),
        "disabled": True,
    },
}

#MODELS
# Token es un modelo que representa un token de acceso y su tipo
class Token(BaseModel):
    access_token: str
    token_type: str
    
# TokenData datos que guardaremos dentro del token 
class TokenData(BaseModel):
    username: str | None = None

#Define la estructura de un usuario aqui agregamos hashed_password para verlo pero general mente se ocultaria
class User(BaseModel):
    username: str
    email: str | None = None
    full_name: str | None = None
    disabled: bool | None = None
    hashed_password: str # general mente se ocultaria

#AUTH HELPERS
def get_user(db: dict, username: str):
    if username in db:
        user_dict = db[username]
        return User(**user_dict)

#authenticate_user autentica un usuario
# Busca si el usuario existe en la DB.
# Si existe, usa verify_password para ver si la contraseña coincide.
# Si todo está bien, devuelve el usuario. Si no, False.
def authenticate_user(fake_db: dict, username: str, password: str):
    if username in fake_db:
        user_dict = fake_db[username]
        if not verify_password(password, user_dict["hashed_password"]):
            return False
        return User(**user_dict)
    return False

# create_access_token crea un token de acceso
# Toma los datos del usuario (username).
# Le pone una fecha de expiración (exp).
# Usa jwt.encode con la SECRET_KEY para firmar el token
def create_access_token(data: dict, expires_delta: timedelta | None = None):
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(minutes=15)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

#FastAPI
app = FastAPI()

# Esto le dice a FastAPI: "Para conseguir un token, el usuario debe ir a la URL /token". 
# También sabe buscar el token en el encabezado Authorization: Bearer <token> de las peticiones.
oauth2_scheme: OAuth2PasswordBearer = OAuth2PasswordBearer(tokenUrl="token")

#get_current_user
#Esta es la función más importante. Se ejecuta automáticamente en cada ruta protegida.
#Recibe el token: FastAPI lo extrae del encabezado.
#Decodifica el token: Usa jwt.decode y la SECRET_KEY para leer la información. Si el token es falso o expiró, falla aquí.
#Valida: Extrae el username y busca al usuario en la DB.
#Retorna el usuario: Si todo es válido, la ruta recibe el objeto User completo.
async def get_current_user(token: Annotated[str, Depends(oauth2_scheme)]):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username = payload.get("sub")
        if username is None:
            raise credentials_exception
        token_data = TokenData(username = username)
    except InvalidTokenError:
        raise credentials_exception
    if token_data.username is None:
        raise credentials_exception
    user = get_user(fake_users_db, username = token_data.username)
    if user is None:
        raise credentials_exception
    return user

async def get_current_active_user(current_user: Annotated[User, Depends(get_current_user)]):
    if current_user.disabled:
        raise HTTPException(status_code=400, detail="Inactive user")
    return current_user

#ROUTES
#Recibe username y password (vía OAuth2PasswordRequestForm).
# Llama a authenticate_user.
# Si es válido, llama a create_access_token y devuelve el JWT.
@app.post("/token", response_model=Token)
async def login(form_data: Annotated[OAuth2PasswordRequestForm, Depends()]):
    user =authenticate_user(fake_users_db, form_data.username, form_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, 
            detail="Incorrect username or password", 
            headers={"WWW-Authenticate": "Bearer"}
        )
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(data={"sub": user.username}, expires_delta=access_token_expires)
    if access_token is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, 
            detail="Incorrect username or password", 
            headers={"WWW-Authenticate": "Bearer"}
        )
    return Token(access_token=access_token, token_type="bearer")

#Depends(get_current_active_user): Antes de entrar a la función, FastAPI ejecuta la validación del token.
# Si el token es inválido, FastAPI devuelve error 401 automáticamente.
# Si es válido, la variable current_user ya tiene los datos del usuario logueado.
# La función solo retorna ese usuario.
@app.get("/users/me", response_model=User)
async def read_users_me(current_user: Annotated[User, Depends(get_current_active_user)]):
    return current_user
