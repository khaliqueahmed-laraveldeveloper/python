from fastapi import FastAPI,Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import DeclarativeBase, sessionmaker
from pydantic import BaseModel, Field
from passlib.context import CryptContext
from jose import jwt, JWTError
from datetime import datetime ,timedelta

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
SECRET_KEY = "SUPER_SECRET_RANDOM_STRING_KEEP_THIS_HIDDEN" 
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

pwd_context= CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password(password:str):
    return pwd_context.hash(password)

def create_access_token(data:dict):
    to_encode=data.copy()
    #i am goint to create jwt here;
    expire=datetime.utcnow() +timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    encoded_jwt=jwt.encode(to_encode,SECRET_KEY,algorithm=ALGORITHM)
    return encoded_jwt

class SignupInputSchema(BaseModel):

    name: str = Field(..., min_length=3)
    email: str = Field(..., min_length=3, max_length=50) 
    password: str = Field(..., min_length=6)

class UserTable(Base):
    
    __tablename__ = "registered_users"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    email = Column(String, unique=True, index=True)
    hashed_password = Column(String)
Base.metadata.create_all(bind=engine)


app=FastAPI()
@app.post('/signup')
def signup_and_login(user:SignupInputSchema):
    db=localSession()
    hashed_password=hash_password(user.password)
    new_user=UserTable(name=user.name,email=user.email,hashed_password=hashed_password)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    access_token=create_access_token(data={"sub": user.email})
    db.close()
    return {"access_token": access_token, "token_type": "bearer"}

# Change OAuth2PasswordRequestForm to your new LoginInputSchema
@app.post("/login")
def login(form_data: SignupInputSchema):  
    db = localSession()
    
    # It still uses form_data.username and form_data.password perfectly!
    user = db.query(UserTable).filter(UserTable.email == form_data.email).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
        
    if not pwd_context.verify(form_data.password, user.hashed_password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
        
    access_token = create_access_token(data={"sub": user.email})
    db.close()
    
    return {"access_token": access_token, "token_type": "bearer"}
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

