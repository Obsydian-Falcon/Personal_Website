from fastapi import FastAPI, Depends
from fastapi.staticfiles import StaticFiles # Import staticfiles module

from pages import router
from database import create_db_and_tables
from config import settings

app = FastAPI(
        dependencies=[Depends(create_db_and_tables, scope="lifespan")], 
        openapi_url=settings.openapi_url)

app.include_router(router)

#=====STATIC FILES======
# Mount a StaticFiles() instance in a specific path.
# First "static" refers to the sub-path this sub-application will be mounted on
# Directory=static refers to the name of the dir that contains my static files 
# name="static" gives it a name that can be used internally by FastAPI
app.mount("/static", StaticFiles(directory="static"), name="static")



