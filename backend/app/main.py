from fastapi import FastAPI, Depends
from app.config.database import get_db

from app.controllers.auth_controller import router as auth_router

from app.controllers.task_controller import router as task_router

# Import JSONResponse to send custom JSON error responses
from fastapi.responses import JSONResponse

# Import Request object to access request details inside the handler
from fastapi import Request

app = FastAPI()

@app.get("/")
def test_db(db=Depends(get_db)):
    db.execute("SELECT 1")
    return {"message": "DB Connected Successfully"}


# Register a global exception handler for all unhandled exceptions
# Catches any unexpected errors across the entire application
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):

    # Return a standardized JSON response instead of exposing internal stack traces
    # status_code=500 indicates server-side error
    # Keeps system secure and user-friendly
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal Server Error"}
    )

app.include_router(auth_router)

app.include_router(task_router)