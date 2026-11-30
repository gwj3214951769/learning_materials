



# def add(a: int,b: int) -> int:
#     return a+b
#
# print(add(2,3))

from typing import Optional
from pydantic import BaseModel


def get_user_name(user_id: int) -> Optional[str]:  #  Optional[str] 与  str | None 同等
    if user_id == 1:
        return '<NAME>'
    return None

print(get_user_name(1))
print(get_user_name(2))
#------------------------------------

class UserA(BaseModel):
    name: str
    email: str | None


class UserB(BaseModel):
    name: str
    email: str | None = None


print(UserB(name='<NAME>'))


def parse_id(value: str | int) -> str :
    return str(value)


print(parse_id(123))
print(parse_id('456'))

#----------------------------
from typing import Literal
ModelType = Literal['A', 'B', 'C']


def chat(message: str, mode: ModelType) -> str:
    if mode == 'A':
        return f"Mode A: {message}"
    if mode == 'B':
        return f"Mode C: {message}"
    if mode == 'C':
        return f"Mode C: {message}"
    else:
        raise ValueError("Invalid mode")


print(chat('Hello', "A"))  #Mode A: Hello

#------------------------
from enum import Enum

class MessageRole(str, Enum):
    USER = 'user'
    ASSISTANT = 'assistant'
    THINKING = 'thinking'


def creat_message(role: MessageRole, content: str) -> dict[str, str]:
    return {"role": role.value, "content": content}


print(creat_message(MessageRole.USER, "Hello"))  #{'role': 'user', 'content': 'Hello'}
print(MessageRole.USER.value)  # user

#----------------------------------------
from typing import TypedDict


class MessageDict(TypedDict):
    role: str
    content: str


message: MessageDict = {
    "role": "user",
    "content": "Hello",
}
print(message)  # {'role': 'user', 'content': 'Hello'}