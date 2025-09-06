import sys
from fastapi import FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

sys.path.append("src")

from exceptions import ExceptionDict
from route import school_routes, focal_routes, admin_routes  


# *FastAPI app initialization
exc = ExceptionDict()
app = FastAPI(
    title="DEPED-BINAN: School Monitoring and Compliance System",
    description="api",
    version="0.1.0",
    docs_url="/docs",
    redoc_url="/redocs",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3001",
        "http://localhost:3000",        # office frontend if same machine
        "http://192.168.90.126:3001", 
        "http://192.168.90.125:3000"
        ],
    allow_credentials=True,
    allow_methods=["*"], #HTTP methods
    allow_headers=["*"]
)

# FRONTEND CONNECTION - Alternative production-ready CORS (uncomment and customize)
# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=settings.ALLOWED_ORIGINS,  # Specific frontend URLs
#     allow_credentials=True,
#     allow_methods=settings.ALLOWED_METHODS.split(","),  # Specific HTTP methods
#     allow_headers=settings.ALLOWED_HEADERS.split(","),  # Specific headers
#     expose_headers=["Content-Disposition"],  # Headers frontend can access
#     max_age=600,  # Preflight request cache time
# )

# FRONTEND CONNECTION - Example endpoint for frontend API testing
# @app.get("/api/frontend-test")
# async def frontend_test_endpoint():
#     """
#     Test endpoint for frontend connection verification
#     Frontend can call GET /api/frontend-test to verify connection
#     """
#     return {
#         "message": "Backend is connected!",
#         "status": "success",
#         "frontend_ready": True,
#         "api_version": "0.1.0"
#     }

# FRONTEND CONNECTION - WebSocket example (uncomment if needed)
# @app.websocket("/ws")
# async def websocket_endpoint(websocket: WebSocket):
#     await websocket.accept()
#     try:
#         while True:
#             data = await websocket.receive_text()
#             await websocket.send_text(f"Message received: {data}")
#     except WebSocketDisconnect:
#         print("Frontend disconnected")

 
#app routers
app.include_router(school_routes.router)
app.include_router(focal_routes.router)
app.include_router(admin_routes.router)

#app exception handlers
async def exc_handler(req, exc): #request, exception
    return JSONResponse(
        status_code = getattr(exc, 'status_code', status.HTTP_500_INTERNAL_SERVER_ERROR),
        content = {"message": getattr(exc, 'detail', str(exc))}
    )  

app.add_exception_handler(exc.get_class("AccountNotFound"), exc_handler)
app.add_exception_handler(exc.get_class("AccountNotVerified"), exc_handler)
app.add_exception_handler(exc.get_class("AccountRegistrationFailed"), exc_handler)
app.add_exception_handler(exc.get_class("NotAcceptable"), exc_handler)
app.add_exception_handler(exc.get_class("SchoolNotFound"), exc_handler)
app.add_exception_handler(exc.get_class("SectionNotFound"), exc_handler)
app.add_exception_handler(exc.get_class("InvalidCredentials"), exc_handler)
app.add_exception_handler(exc.get_class("UpdateFailed"), exc_handler)
app.add_exception_handler(exc.get_class("NoTaskFound"), exc_handler)
app.add_exception_handler(exc.get_class("NoCommentFound"), exc_handler)
app.add_exception_handler(exc.get_class("CommentCreationFailed"), exc_handler)
app.add_exception_handler(exc.get_class("RetrievingTasksFailed"), exc_handler)
app.add_exception_handler(HTTPException, exc_handler)
app.add_exception_handler(Exception, exc_handler)

def dev():
    """Start the application in development mode"""
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)

if __name__ == "__main__":
    dev()

