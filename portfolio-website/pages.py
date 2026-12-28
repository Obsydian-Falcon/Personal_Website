from fastapi import Request, HTTPException, APIRouter, Form, Query # Information about the incoming visit. 
from fastapi.responses import HTMLResponse, FileResponse, RedirectResponse
from fastapi.templating import Jinja2Templates # Import jinja2
from projects import projects
from typing import Annotated
from pydantic import StringConstraints, EmailStr

router = APIRouter()

#=====TEMPLATING======
templates = Jinja2Templates(directory="templates") # Templates object that can be reused later.

#======MAIN APPLICATION====
@router.get("/", response_class=HTMLResponse)
async def get_index(request: Request):
    return templates.TemplateResponse(
        request=request, name="index.html"        
    )

@router.get("/contact", response_class=HTMLResponse)
async def get_contact(request: Request):
    return templates.TemplateResponse(
        request=request, name="contact.html"
    )

@router.get("/portfolio", response_class=HTMLResponse)
async def get_portfolio(request: Request):
    return templates.TemplateResponse(
        request=request, name="portfolio.html", context={"projects":projects}
    )

# Making a template for projects. Each project will follow this template
@router.get("/portfolio/{project_slug}", response_class=HTMLResponse)
async def get_project(request: Request, project_slug: str):
    for project in projects:
        if project_slug == project["slug"]:
            return templates.TemplateResponse(
                request=request, name="project.html", context={"project":project}
            )
    raise HTTPException(status_code=404, detail="Page not found")

# Get robots.txt
@router.get("/robots.txt", response_class=FileResponse)
async def get_robots():
    return FileResponse("./static/robots.txt")

# Thank you page to redirect people who submitted a message to
@router.get("/thank-you", response_class=HTMLResponse)
async def get_thank_you(request: Request):
    return templates.TemplateResponse(
        request=request, name="thank_you.html"
    )

# Get contact form information
@router.post("/contact-handler")
async def handle_contact(
        request: Request, 
        user_name: Annotated[str, Form(), StringConstraints(strip_whitespace=True, min_length=1, max_length=100)], 
        user_email: Annotated[EmailStr, Form(max_length=100)], 
        user_message: Annotated[str, Form(), StringConstraints(strip_whitespace=True, min_length=1, max_length=2500)],
        user_website: Annotated[str, Form()] = ""
        ):
    # A bot is caught
    if user_website:
        print("Caught a bot")
        return RedirectResponse(request.url_for('get_thank_you'), status_code=303)
    return RedirectResponse(request.url_for('get_thank_you'), status_code=303)




