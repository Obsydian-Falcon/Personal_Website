from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles # Import staticfiles module
from pages import router

app = FastAPI()

app.include_router(router)

#=====STATIC FILES======
# Mount a StaticFiles() instance in a specific path.
# First "static" refers to the sub-path this sub-application will be mounted on
# Directory=static refers to the name of the dir that contains my static files 
# name="static" gives it a name that can be used internally by FastAPI
app.mount("/static", StaticFiles(directory="static"), name="static")



