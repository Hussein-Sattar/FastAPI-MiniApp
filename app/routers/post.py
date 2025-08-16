from fastapi import APIRouter, HTTPException, Response, status,Depends
from app.database import get_db
from sqlalchemy.orm import Session
from sqlalchemy import func, select
from .. import  models, schemas
from ..oauth2 import get_current_user

router = APIRouter(
    prefix="/posts",
    tags=["Posts"]
)

@router.get("/", response_model= list[schemas.Post])
def get_all_posts(limit:int = 10, skip:int = 0, db:Session = Depends(get_db)):

    #posts = db.query(models.Post).offset(skip).limit(limit).all()

    result = db.execute(
    select(models.Post, func.count(models.Vote.post_id).label("votes"))
    .join(models.Vote, models.Post.post_id == models.Vote.post_id, isouter=True).limit(limit).offset(skip)
    .group_by(models.Post.post_id)
    ).mappings().all()

    return result


@router.post("/",status_code=status.HTTP_201_CREATED ,response_model=schemas.PostResponse)
def create_post(post: schemas.PostCreate, db:Session = Depends(get_db),  user_data = Depends(get_current_user)):
    new_post = models.Post(user_id= user_data.id, **post.model_dump()) 
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    return new_post


@router.get("/{id}", response_model= schemas.Post)
def get_post(id:int ,db:Session = Depends(get_db)):

    post = db.execute(
    select(models.Post, func.count(models.Vote.post_id).label("votes"))
    .join(models.Vote, models.Post.post_id == models.Vote.post_id, isouter=True)
    .group_by(models.Post.post_id)
    .filter(models.Post.post_id == id)
    ).mappings().first()

    if not post:
        raise HTTPException(status_code= status.HTTP_404_NOT_FOUND,
                            detail= f"post with the id {id} does not exist")
    return post


@router.delete("/{id}", response_model= schemas.PostResponse)
def delete_post(id:int ,db:Session = Depends(get_db),  user_data = Depends(get_current_user)):
    post = db.query(models.Post).filter(models.Post.post_id == id).first()
    if not post:
        raise HTTPException(status_code= status.HTTP_404_NOT_FOUND,
                            detail= f"post with the id {id} does not exist")
    
    if post.user_id != user_data.id:
        raise HTTPException(status_code= status.HTTP_403_FORBIDDEN,
                            detail= f"Not authorized to do such an action")
    db.delete(post)
    db.commit()
    return Response(status_code= status.HTTP_204_NO_CONTENT)