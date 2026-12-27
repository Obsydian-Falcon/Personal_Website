from fastapi import FastAPI, Request, HTTPException # Information about the incoming visit. 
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
      "description": 
      [
          "Tank Wars is a top-down tank battle arena where you pick your tank and go head-to-head with other players on a shared server, all fighting for the highest score. Scattered around the arena are power-ups that charge up a high-powered laser shot, which can turn a match around fast.",
          "My partner and I built it over a semester for Software Practice (CS 3500), completely from scratch using .NET and Windows Forms. Under the hood, the game runs on a client/server setup: the server keeps track of the whole game world, and each player's client sends and receives updates as standard JSON messages.",
          "To keep everything organized, we structured the project around the MVC (Model-View-Controller) pattern, keeping the game's data and rules separate from what's drawn on screen and from the code that handles player input. That separation made it much easier to work on one part of the game without breaking another."
      ],
      "tags": [".NET", "Windows Forms", "JSON", "C#", "Visual Studio"],
      "slug": "tank-wars",
    },
    {
      "title": "Population Simulator", 
      "summary":"A simple project to mimic fox and rabbit populations", 
      "tags": ["C++", "gcc"],
      "slug": "population-simulator",
    },
    {
      "title": "ShowSpotter", 
      "summary":"A website to show local shows happening in your area", 
      "tags": ["JavaScript", "React", "CSS", "AWS"],
      "slug": "showspotter",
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

# Making a template for projects. Each project will follow this template
@app.get("/portfolio/{project_slug}", response_class=HTMLResponse)
async def get_project(request: Request, project_slug: str):
    for project in projects:
        if project_slug == project["slug"]:
            return templates.TemplateResponse(
                request=request, name="project.html", context={"project":project}
            )
    raise HTTPException(status_code=404, detail="Page not found")
