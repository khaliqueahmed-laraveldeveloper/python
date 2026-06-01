from fastapi import FastAPI

app=FastAPI()

@app.get('/')
def home():
    return{'message':'This is pakistan headquater'}


def message():
    return f"value of this is {22}"

app.get('/home')(message)

@app.post('/user/create')
def create_user(user: dict):
    return  user

