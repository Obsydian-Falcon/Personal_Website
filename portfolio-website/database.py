from typing import Annotated
from datetime import datetime, timezone

from fastapi import Depends 
from sqlmodel import Field, SQLModel, create_engine, Session

class Message(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str = Field(index=True) # Index on names so we can lookup fast by name
    email: str
    message: str
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))


#====CREATE AN ENGINE====
sqlite_file_name="database.db"
sqlite_url=f"sqlite:///{sqlite_file_name}"

connect_args = {"check_same_thread": False}
engine = create_engine(sqlite_url, connect_args=connect_args)

#====CREATE TABLES====
def create_db_and_tables():
    SQLModel.metadata.create_all(engine)

#====CREATE A SESSION====
# A session is what stores objects in memory, then uses the engine to communicate with the database.
def get_session():
    with Session(engine) as session:
        yield session

SessionDep = Annotated[Session, Depends(get_session)]

