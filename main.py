from fastapi import FastAPI
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker
from sqlalchemy import Column, Integer , String
from pydantic import BaseModel

class Base(DeclarativeBase):
    pass


#Schema for user creation
class UserCreate(BaseModel):
    name: str
    email: str
    
DATABASE_URL="sqlite:///./test.db"
engine = create_engine(DATABASE_URL)
#this is model for database
class User(Base):
    __tablename__="users"
    id=Column(Integer,primary_key=True,index=True)
    name=Column(String)
    email=Column(String)

Base.metadata.create_all(bind=engine)
print("Table created successfully")


localSession=sessionmaker(bind=engine,autocommit=False,autoflush=False)


app=FastAPI()

@app.get('/')
def home():
    return{'message':'This is pakistan headquater'}


def message():
    return f"value of this is {22}"

app.get('/home')(message)

@app.post('/user/create')
def create_user(user:UserCreate):
   db=localSession()
   new_user=User(name=user.name,email=user.email)
   db.add(new_user)
   db.commit()
   db.refresh(new_user)
   db.close()
   return new_user
@app.get('/user/{user_id}')
def get_user(user_id: int):
    db=localSession()
    user=db.query(User).filter(User.id==user_id).first()
    db.close()
    return user.json()
