from fastapi import FastAPI
app=FastAPI()

@app.get("/")
def index_page():
    return {"msg":"created index Page"}

@app.post("/create")
def create_user():
    return{"msg":"user create successfully"}

@app.get("/read")
def get_user():
    print("User read success")
    return{"msg":"user read successfully"}

@app.put("/update")
def update_user():
    return{"msg":" user update successfully"}

@app.delete("/delete")
def delete_user():
    return{"msg":"User deleted successfully"}