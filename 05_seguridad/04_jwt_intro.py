# Instalamos pip install PyJWT para poder usarlo en nuestro proyectos de FastAPI
import jwt
import datetime

SECRET_KEY = "09d25e094faa6ca2556c818166b7a9563b93f7099f6f0f4caa6cf63b88e8d3e7"

payload = {
    "username": "JaimeRodriguez",
    "role": "admin",
    "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=1)
}

#Crear el token 
token = jwt.encode(payload, SECRET_KEY, algorithm="HS256")
print(token)

#verificar el token
try:
    decoded = jwt.decode(token, , algorithms=["HS256"])
    print(decoded)
except jwt.ExpiredSignatureError:
    print("Token expirado")
except jwt.InvalidTokenError:
    print("Token inválido")

    #pip install "passlib[bcrypt]" con esto encriptamos el password 