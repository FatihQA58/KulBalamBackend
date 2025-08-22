from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from db import db_postlike, db_post
from db.database import get_db
from db.db_user import User
from fastapi.security import OAuth2PasswordBearer
from auth.authentication import get_current_user


oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

router = APIRouter(
    prefix="/likes",
    tags=["likes"]
)

@router.post("/{post_id}")
def like_post(post_id: int, db: Session = Depends(get_db), token: str = Depends(oauth2_scheme)):
    current_user = get_current_user(token=token, db=db)

    post = db_post.get_post_by_id(db, post_id)
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")

    if post.user_id == current_user.id:
        raise HTTPException(status_code=400, detail="You can't like your own post")

    like_exists = db_postlike.get_like(db, post_id, current_user.id)
    if like_exists:
        raise HTTPException(status_code=400, detail="Already liked")

    return db_postlike.create_like(db, post_id, current_user.id)


@router.delete("/{post_id}")
def unlike_post(post_id: int, db: Session = Depends(get_db), token: str = Depends(oauth2_scheme)):
    current_user = get_current_user(token=token, db=db)

    like = db_postlike.get_like(db, post_id, current_user.id)
    if not like:
        raise HTTPException(status_code=404, detail="Like not found")

    return db_postlike.remove_like(db, like)
