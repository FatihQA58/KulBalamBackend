from sqlalchemy import Column, Integer, ForeignKey, DateTime
from sqlalchemy.orm import relationship, Session
from db.database import Base
from datetime import datetime

class PostLike(Base):
    __tablename__ = "postlikes"

    id = Column(Integer, primary_key=True, index=True)
    post_id = Column(Integer, ForeignKey("posts.id"))
    user_id = Column(Integer, ForeignKey("users.id"))
    created_at = Column(DateTime, default=datetime.utcnow)

    post = relationship("Post", back_populates="likes")
    user = relationship("User")

def get_like(db: Session, post_id: int, user_id: int):
    return db.query(PostLike).filter_by(post_id=post_id, user_id=user_id).first()

def create_like(db: Session, post_id: int, user_id: int):
    new_like = PostLike(post_id=post_id, user_id=user_id)
    db.add(new_like)
    db.commit()
    db.refresh(new_like)
    return {"message": "Post liked"}

def delete_like(db: Session, like: PostLike):
    db.delete(like)
    db.commit()
    return {"message": "Like removed"}

    
