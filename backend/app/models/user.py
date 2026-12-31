from fastapi_users_db_sqlalchemy import SQLAlchemyBaseUserTableUUID

from app.db import Base


#This is a user account
class User(SQLAlchemyBaseUserTableUUID, Base):
    __tablename__ = "users"
