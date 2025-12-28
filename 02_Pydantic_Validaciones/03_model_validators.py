# After
# Before
# Wrap
from typing_extensions import Self
from pydantic import BaseModel, model_validator

class UserModel(BaseModel):
    username: str
    password: str
    repeat_password: str

    @model_validator(mode="after")
    def check_pasword(self) -> Self:
        if self.password != self.repeat_password:
            raise ValueError("Las contraseñas no coinciden")
        return self

user1: UserModel = UserModel(username="Marcus", password="1234", repeat_password="1234")