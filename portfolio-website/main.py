from fastapi import FastAPI, Request # Information about the incoming visit. 
from fastapi.responses import HTMLResponse 
from fastapi.staticfiles import StaticFiles # Import staticfiles module
from fastapi.templating import Jinja2Templates # Import jinja2

app = FastAPI()

#=====STATIC FILES======
# Mount a StaticFiles() instance in a specific path.
# First "static" refers to the sub-path this sub-application will be mounted on
# Directory=static refers to the name of the dir that contains my static files 
# name="static" gives it a name that can be used internally by FastAPI
app.mount("/static", StaticFiles(directory="static"), name="static")

#=====TEMPLATING======
templates = Jinja2Templates(directory="templates") # Templates object that can be reused later.

#======LISTS AND DICTIONARIES=====
projects = [
    {
      "title": "Tank Wars", 
      "summary":"A game like Wii Play's Tanks!", 
      "tags": ["C#", "Visual Studio"],
    },
    {
      "title": "Population Simulator", 
      "summary":"A simple project to mimic fox and rabbit populations", 
      "tags": ["C++", "gcc"],
    },
    {
      "title": "ShowSpotter", 
      "summary":"A website to show local shows", 
      "tags": ["C++", "gcc"],
    },
]

#======MAIN APPLICATION====
@app.get("/", response_class=HTMLResponse)
async def get_index(request: Request):
    return templates.TemplateResponse(
        request=request, name="index.html"        
    )

@app.get("/contact", response_class=HTMLResponse)
async def get_contact(request: Request):
    return templates.TemplateResponse(
        request=request, name="contact.html"
    )

@app.get("/portfolio", response_class=HTMLResponse)
async def get_portfolio(request: Request):
    return templates.TemplateResponse(
        request=request, name="portfolio.html", context={"projects":projects}
    )

