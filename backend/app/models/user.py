from fastapi_users_db_sqlalchemy import SQLAlchemyBaseUserTableUUID

from app.db import Base


#Email, password and ID columns come from fastapi-users
class User(SQLAlchemyBaseUserTableUUID, Base):
    __tablename__ = "users"
