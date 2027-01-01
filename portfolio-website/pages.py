# ===== IMPORTS =====
# Standard library
from typing import Annotated

# Third-party
from fastapi import APIRouter, Form, HTTPException, Request, BackgroundTasks
from fastapi.responses import FileResponse, HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from pydantic import EmailStr, StringConstraints

# Local
from projects import projects
from database import Message, SessionDep
from notify import send_contact_notification


# ===== SETUP =====
router = APIRouter()

# Templates object, reused by every route that renders a page
templates = Jinja2Templates(directory="templates")


# ===== PAGES =====

# Home / About Me
@router.get("/", response_class=HTMLResponse)
async def get_index(request: Request):
    return templates.TemplateResponse(
        request=request, name="index.html"
    )


# Contact page (holds the contact form)
@router.get("/contact", response_class=HTMLResponse)
async def get_contact(request: Request):
    return templates.TemplateResponse(
        request=request, name="contact.html"
    )

# Resume page (holds i-frame for PDF)
@router.get("/resume", response_class=HTMLResponse)
async def get_resume(request: Request):
    return templates.TemplateResponse(
        request=request, name="resume.html"
    )

# Portfolio: a card for every project
@router.get("/portfolio", response_class=HTMLResponse)
async def get_portfolio(request: Request):
    return templates.TemplateResponse(
        request=request, name="portfolio.html", context={"projects": projects}
    )


# One route serves every project page, looked up by slug
@router.get("/portfolio/{project_slug}", response_class=HTMLResponse)
async def get_project(request: Request, project_slug: str):
    for project in projects:
        if project_slug == project["slug"]:
            return templates.TemplateResponse(
                request=request, name="project.html", context={"project": project}
            )
    raise HTTPException(status_code=404, detail="Page not found")


# Thank-you page, where visitors land after submitting the contact form
@router.get("/thank-you", response_class=HTMLResponse)
async def get_thank_you(request: Request):
    return templates.TemplateResponse(
        request=request, name="thank_you.html"
    )

# Sitemap for crawlers
@router.get("/sitemap.xml")
async def get_sitemap(request: Request):
    return templates.TemplateResponse(
        request=request, name="sitemap.xml", context={"projects": projects}, media_type="text/xml" 
    )

# ===== FILES =====

# robots.txt: tells AI training crawlers to stay out
@router.get("/robots.txt", response_class=FileResponse)
async def get_robots():
    return FileResponse("./static/robots.txt")


# ===== FORMS =====

# Receive the contact form, validate it, then redirect (Post/Redirect/Get)
@router.post("/contact-handler")
async def handle_contact(
    request: Request,
    user_name: Annotated[
        str,
        Form(),
        StringConstraints(strip_whitespace=True, min_length=1, max_length=100),
    ],
    user_email: Annotated[EmailStr, Form(max_length=100)],
    user_message: Annotated[
        str,
        Form(),
        StringConstraints(strip_whitespace=True, min_length=1, max_length=2500),
    ],
    session: SessionDep,
    background_tasks: BackgroundTasks,
    user_website: Annotated[str, Form()] = "",  # Honeypot: humans leave it empty
):
    # A bot filled in the honeypot: give it the normal redirect, do nothing else
    if user_website:
        return RedirectResponse(request.url_for("get_thank_you"), status_code=303)
    
    # Build a message object with the information given and save it to the db
    new_message = Message(name=user_name, email=str(user_email), message=user_message)
    session.add(new_message)
    session.commit()
    
    # Add a background task to send the message notification
    background_tasks.add_task(
        send_contact_notification, user_name, str(user_email), user_message
    )

    # Redirect to the thank you page
    return RedirectResponse(request.url_for("get_thank_you"), status_code=303)
