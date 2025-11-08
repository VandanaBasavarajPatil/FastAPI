from fastapi import FastAPI
# from fastapi.params import Body
from pydantic import BaseModel
# from sqlalchemy.sql.functions import user
# from random import randrange
# from fastapi import Response, status
# from fastapi import FastAPI, Depends, Response, status, HTTPException
# import psycopg2
# from psycopg2.extras import RealDictCursor
# from sqlalchemy.orm import Session
# import time
from . import models
from .database import engine
# from passlib.context import CryptContext
from .routers import post,user,auth,vote
from .config import settings
from app.config import settings
from fastapi.middleware.cors import CORSMiddleware



# from app import utils
# import bcrypt





# pwd_context= CryptContext(schemes=["bcrypt"], deprecated="auto")
#models.Base.metadata.create_all(bind=engine)

app= FastAPI()

origins = ["*"]


app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)




# class Post(BaseModel):
#     title: str
#     content: str
#     published: bool = True


# while True:
#     try:
#         conn=psycopg2.connect(host='localhost', database='FastApi', user='postgres', password='vandanapatil@56', cursor_factory=RealDictCursor)
#         cursor=conn.cursor()
#         print("DataBase connection was successful!")
#         break
#     except Exception as error:
#         print("Connecting to database failed")
#         print("Error:", error)
#         time.sleep(2)



# class UpdatePost(BaseModel):
#     title: str
#     content: str
#     published: bool

# my_posts=[{"title":"title of post 1", "content":"content of post 1", "id":1},{"title":"favorite fruit", "content":"content of post 2", "id":2}]

# def find_post(id):
#         for p in my_posts:
#                 if p['id'] == id:
#                    return p
                
# def find_index_post(id: int):
#       for i,p in enumerate(my_posts):
#             if p['id'] == id:
#                   return i
#       return None

app.include_router(post.router)
app.include_router(user.router)
app.include_router(auth.router)
app.include_router(vote.router)
     

@app.get("/")
def root():
        return {"message": " Hello World"}

# @app.get("/sqlalchemy")
# def test_post(db: Session = Depends(get_post_db)):
#     posts=db.query(models.Post).all()
   
#     return {"data": posts}







# @app.get("/posts",response_model=list[schemas.Post])
# def get_posts(db:Session = Depends(get_post_db)):
#     #cursor.execute("SELECT * FROM posts")
#    # posts=cursor.fetchall()
#     #print(posts)
#     posts=db.query(models.Post).all()
#     return posts


# @app.post("/posts",status_code=status.HTTP_201_CREATED,response_model=schemas.Post) 
# def create_posts(new_post: schemas.Postcreate,db: Session = Depends(get_post_db)):
    
#     cursor.execute("INSERT INTO posts (title, content, published) VALUES (%s, %s, %s) RETURNING *", 
#                    (new_post.title, new_post.content, new_post.published))
#     new_post = cursor.fetchone()
#     conn.commit()
#     return  new_post



# @app.get("/posts/{id}",response_model=schemas.Post)
# def get_post(id:int,db:Session = Depends(get_post_db)):
#     #  cursor.execute("SELECT * FROM posts WHERE id = %s",(str(id)))
#     #  post=cursor.fetchone()
#      post=db.query(models.Post).filter(models.Post.id==id).first()
#      print(post)
#      if not post:
#            raise  HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"post with id: {id} was not found")  
     
     
#      return post



    
# @app.delete("/posts/{id}",status_code=status.HTTP_204_NO_CONTENT)
# def delete_post(id: int, db: Session = Depends(get_post_db)):
#     # cursor.execute("DELETE FROM posts WHERE id = %s RETURNING *", (str(id),))
#     # deleted_post = cursor.fetchone()
#     # conn.commit()
#     post=db.query(models.Post).filter(models.Post.id == id)
#     delete_post=post.first()

#     # Handle case when post not found
#     if post.first() == None:
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
#                             detail=f"Post with id {id} not found")

    
#     # HTTP 204 means “No Content” — so no message body is needed
#     # return Response(status_code=status.HTTP_204_NO_CONTENT)
#     post.delete(synchronize_session=False)
#     db.commit()



# @app.put("/posts/{id}")
# def update_post(id: int, updated_post: schemas.Postcreate, db: Session = Depends(get_post_db)):
#     # cursor.execute("UPDATE posts SET title = %s, content = %s, published = %s WHERE id = %s RETURNING *",
#     #                (updated_post.title, updated_post.content, updated_post.published, str(id)))
    

#     # updated_post = cursor.fetchone()

#     # conn.commit()   
#     post_query=db.query(models.Post).filter(models.Post.id == id)
#     post_data=post_query.first()

   
#     if post_data == None:
#           raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"post with id: {id} was not found")    
#     post_query.update(updated_post.dict(),synchronize_session=False)
#     db.commit()
#     db.refresh(post_data) 
#     return post_data



# @app.post("/users/",status_code=status.HTTP_201_CREATED,response_model=schemas.UserOut)
# def create_user(user:schemas.UserCreate,db: Session = Depends(get_post_db)):

#     # hash the password - user.password
#     hashed_password= utils.hash_password(user.password)
#     user.password=hashed_password
#     new_user=models.User(**user.dict())
#     db.add(new_user)
#     db.commit()
#     db.refresh(new_user)
#     return new_user


# @app.get("/users/{id}",response_model=schemas.UserOut)
# def get_user(id:int,db:Session = Depends(get_post_db)):
#      user=db.query(models.User).filter(models.User.id==id).first()
#      print(user)
#      if not user:
#            raise  HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"user with id: {id} was not found")  
#      return user

          