from typing import Union

from fastapi import FastAPI, Request

import sys
import os

# Add the directory of the Conn module to the system path
sys.path.append(os.path.abspath('conn'))
sys.path.append(os.path.abspath('generatepass'))
from users.UserModel import UserModel
# Import the Conn class
from Conn import Conn
from GeneratePass import GeneratePass

# Create an instance of the Conn class
conn_instance = Conn()


app = FastAPI()

@app.get('/')
def read_root():
    return { "hello": "world"}


@app.post("/add_user")
async def add_user(request : Request):
    data = await request.json()
    new_pass = GeneratePass()
    user = UserModel()
    user.set_balance(data['balance'])
    user.set_email(data['email'])
    user.set_first_name(data['firstname'])
    user.set_last_name(data['lastname'])
    user.set_group(data['group'])
    user.set_leverage(data['leverage'])
    user.set_phone(data['phone'])
    return{
        "trader_password":  new_pass.generate(),
        "user_balance": user.get_first_name(),
        "leverage": user.get_leverage(),
        "group" : user.get_group(),
        "phone": user.get_phone(),
        "email" : user.get_email()
    }