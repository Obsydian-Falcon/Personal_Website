import time

from fastapi import FastAPI, Depends, Request
from fastapi.staticfiles import StaticFiles  # Import staticfiles module

from pages import router
from database import create_db_and_tables
from config import settings


app = FastAPI(
    dependencies=[Depends(create_db_and_tables, scope="lifespan")],
    openapi_url=settings.openapi_url
)

app.include_router(router)

# This matters for me since I want to add security headers to response for best practices.
@app.middleware("http")
async def add_security_headers(request: Request, call_next):
    response = await call_next(request)
    response.headers["X-Content-Type-Options"] = "nosniff" # Don't let the browser interpret what MIME type a file is, it must be explicit, avoids XSS
    response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin" # Send origin, path, and query string when performing a same-origin request. Don't send the Referer header to less secure destinations (HTTPS -> HTTP)
    response.headers["Permissions-Policy"] = "geolocation=(), camera=(), microphone=()" # Don't allow location, webcam, or microphone access for my site. 
    # Default src is the fallback for loading resources only, so anything not EXPLICITLY NAMED gets the value of default src.
    path = request.url.path 
    # If the docs or redocs aren't in the path, enforce.
    # Otherwise, let docs load for debugging and whatnot
    if not path.startswith(("/docs", "/redoc")):
        response.headers["Content-Security-Policy-Report-Only"] = (
            "default-src 'self'; "
            "style-src 'self'; "
            "font-src 'self'; "
            "img-src 'self'; "
            "script-src 'none'; "
            "form-action 'self'; "
            "frame-ancestors 'none'; "
            "object-src 'none'; "
            "base-uri 'self'; "
        )
    return response



#=====STATIC FILES======
# Mount a StaticFiles() instance in a specific path.
# First "static" refers to the sub-path this sub-application will be mounted on
# Directory=static refers to the name of the dir that contains my static files
# name="static" gives it a name that can be used internally by FastAPI
app.mount("/static", StaticFiles(directory="static"), name="static")
