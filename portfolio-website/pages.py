from fastapi import Request, HTTPException, APIRouter # Information about the incoming visit. 
from fastapi.responses import HTMLResponse, FileResponse
from fastapi.templating import Jinja2Templates # Import jinja2
from projects import projects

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

