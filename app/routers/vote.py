from fastapi import APIRouter, HTTPException, Response, status,Depends
from app.database import get_db
from sqlalchemy.orm import Session
from .. import  models, schemas
from ..oauth2 import get_current_user

router = APIRouter(
    prefix="/votes",
    tags=["Vote"]
)

@router.post("/", status_code= status.HTTP_201_CREATED)
def vote(
    vote: schemas.Vote,
    db:Session = Depends(get_db),
    current_user:schemas.TokenData= Depends(get_current_user)
    ):

    post_to_vote = db.query(models.Post).filter(models.Post.post_id == vote.post_id).first()
    if not post_to_vote:
           raise HTTPException(status_code= status.HTTP_404_NOT_FOUND, detail=f"post does not exist")
    
    found_vote = db.query(models.Vote).filter(models.Vote.post_id == vote.post_id, models.Vote.user_id == current_user.id).first()

    if vote.direction == 1:
        if found_vote:
            raise HTTPException(status_code= status.HTTP_409_CONFLICT, 
                                detail=f"user {current_user.id} has already voted on post {vote.post_id}")
        
        new_vote = models.Vote(post_id = vote.post_id, user_id = current_user.id)
        db.add(new_vote)
        db.commit()
        return {"message": "successfully added a vote"}
    else:
        if not found_vote:
           raise HTTPException(status_code= status.HTTP_404_NOT_FOUND, detail=f"vote does not exist")
        db.delete(found_vote)
        db.commit()
        return {"message": "successfully deleted a vote"}