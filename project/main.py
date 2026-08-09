from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.openapi.docs import get_swagger_ui_html
from fastapi.openapi.utils import get_openapi
from database import engine, Base
import models
from routes import auth_routes
from errors import add_error_handlers
from swagger_ui_bundle import swagger_ui_path

Base.metadata.create_all(bind=engine)
models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="High Performance Web Dev Application",
    version="1.0",
    docs_url=None,
    redoc_url=None,
)

def custom_openapi():
    if app.openapi_schema:
        return app.openapi_schema
    openapi_schema = get_openapi(
        title="High Performance Web Dev Application",
        version="1.0",
        openapi_version="3.0.3",
        routes=app.routes,
    )
    app.openapi_schema = openapi_schema
    return app.openapi_schema

app.openapi = custom_openapi

app.mount(
    "/swagger-ui",
    StaticFiles(directory=swagger_ui_path),
    name="swagger-ui"
)

@app.get("/docs", include_in_schema=False)
async def custom_swagger_ui():
    return get_swagger_ui_html(
        openapi_url="/openapi.json",
        title="High Performance Web Dev Application",
        swagger_js_url="/swagger-ui/swagger-ui-bundle.js",
        swagger_css_url="/swagger-ui/swagger-ui.css",
    )

@app.get("/")
async def root():
    return {
        "message": "Welcome to the High Performance Web Dev Application API",
        "version": "1.0",
        "docs": "/docs"
    }

app.include_router(auth_routes.router)
add_error_handlers(app)