from fastapi import FastAPI
from pydantic import BaseModel
app=FastAPI()
users=[]
class User(BaseModel):
    uid:int
    uname:str
    loc:str

@app.post("/create")
def create_user(user:User):
    print(user)
    users.append(user)
    return {"message":"User create successfully"}

@app.get("/read")
def read_user():
    return users
