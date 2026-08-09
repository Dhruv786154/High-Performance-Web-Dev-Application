from fastapi import Request
from fastapi.responses import JSONResponse
from fastapi import FastAPI

def add_error_handlers(app: FastAPI):

    @app.exception_handler(404)
    async def not_found_handler(request: Request, exc):
        return JSONResponse(
            status_code=404,
            content={"error": "Not Found", "message": "The resource you requested does not exist"}
        )

    @app.exception_handler(401)
    async def unauthorized_handler(request: Request, exc):
        return JSONResponse(
            status_code=401,
            content={"error": "Unauthorized", "message": "Invalid or expired token"}
        )

    @app.exception_handler(400)
    async def bad_request_handler(request: Request, exc):
        return JSONResponse(
            status_code=400,
            content={"error": "Bad Request", "message": "Invalid input data"}
        )

    @app.exception_handler(500)
    async def server_error_handler(request: Request, exc):
        return JSONResponse(
            status_code=500,
            content={"error": "Server Error", "message": "Something went wrong on our end"}
        )