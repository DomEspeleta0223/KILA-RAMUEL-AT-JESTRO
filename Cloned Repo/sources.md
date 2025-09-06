MARK IAN RESOURCE
config.py
-----
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    MYSQL_HOST: str
    MYSQL_PORT: str
    MYSQL_USER: str
    MYSQL_PASSWORD: str
    MYSQL_DB: str
    
    @property
    def DATABASE_URL(self) -> str:
        return f"mysql+aiomysql://{self.MYSQL_USER}:{self.MYSQL_PASSWORD}@{self.MYSQL_HOST}:{self.MYSQL_PORT}/{self.MYSQL_DB}"

    class Config: 
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = True

# Initialize settings
settings = Settings()

database.py
----
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker, declarative_base
from config import settings

# Create async engine
engine = create_async_engine(
    settings.DATABASE_URL,
    echo=True,  # Set to False in production
    future=True
)

# Create async session factory
AsyncSessionLocal = sessionmaker(
    engine,
    class_=AsyncSession,
    expire_on_commit=False,
    autocommit=False,
    autoflush=False
)

# Base class for models
Base = declarative_base()

# Dependency to get database session
async def get_db():
    async with AsyncSessionLocal() as session:
        try:
            yield session
            await session.commit()
        except Exception:
            await session.rollback()
            raise
        finally:
            await session.close()

main.py
----
import os
import sys
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException, status, Depends
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from sqlalchemy.ext.asyncio import AsyncSession

load_dotenv()
python_path = os.getenv("PYTHONPATH", "src")
sys.path.append(python_path)

from exceptions import ExceptionDict
from route import school_routes, focal_routes, admin_routes
from database import engine, Base, get_db

#app initialization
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
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

# Database initialization
@app.on_event("startup")
async def startup_db():
    async with engine.begin() as conn:
        # await conn.run_sync(Base.metadata.drop_all)  # Uncomment to reset database
        await conn.run_sync(Base.metadata.create_all)
    print("✅ Database tables created successfully")

# Health check with database connection test
@app.get("/health")
async def health_check(db: AsyncSession = Depends(get_db)):
    try:
        # Test database connection
        result = await db.execute("SELECT 1")
        db_status = "connected" if result.scalar() == 1 else "disconnected"
        return {
            "status": "healthy", 
            "database": db_status,
            "message": "API and database are running successfully"
        }
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=f"Database connection failed: {str(e)}"
        )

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
app.add_exception_handler(exc.get_class("SchoolNotFound"), exc_handler)
app.add_exception_handler(exc.get_class("SectionNotFound"), exc_handler)
app.add_exception_handler(exc.get_class("InvalidCredentials"), exc_handler)
app.add_exception_handler(exc.get_class("UpdateFailed"), exc_handler)
app.add_exception_handler(HTTPException, exc_handler)
app.add_exception_handler(Exception, exc_handler)

# Entry point functions for project.scripts
def main():
    """Start the application in production mode"""
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

def dev():
    """Start the application in development mode"""
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)

if __name__ == "__main__":
    dev()

Usage in route in route 
----
from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession
from database import get_db

@router.get("/schools")
async def get_schools(db: AsyncSession = Depends(get_db)):
    # Your database operations here
    result = await db.execute("SELECT * FROM schools")
    schools = result.scalars().all()
    return schools
______________________________________


DOMINIC RESOURCE

# This is the exact logic you described
def get_comments_for_task(all_comments, task_id):
    comments_for_this_task = []
    for comment in all_comments:
        if comment['task_id'] == task_id: # <-- This is the key line
            comments_for_this_task.append(comment)
    return comments_for_this_task

# This is for a simple comment model
from pydantic import BaseModel
from datetime import datetime

class Comment(BaseModel):
    comment_id: str
    task_id: str  # This is the link
    sender_user_id: str  # e.g., "SCHOOL-0001"
    text: str
    posted_at: datetime

    class Config:
        from_attributes = True # Allows conversion from a database model (ORM)

# This is the Key Endpoint: Get a specific Task with its Comments

from fastapi import HTTPException

@app.get("/tasks/{task_id}", response_model=dict) # We'll return a custom response
async def get_task_with_comments(task_id: int):
    """
    Fetch a specific task and all comments attached to it.
    This demonstrates the relationship.
    """

    # 1. Get the task from the database (simplified with a fake function)
    task = await get_task_from_db(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    
    # 2. Get ALL comments from the database
    all_comments = await get_all_comments_from_db()

    # 3. YOUR LOGIC: Filter to find comments for this task
    def comment_per_task():
        task_comments = [] #will always start empty
        for comment in all_comments:
            if comment.task_id == task_id: # <- The relationship check
                task_comments.append(comment)

    # 4. Structure the response
    response = {
        "task": task,
        "comments": task_comments # The filtered list of comments
    }

    return response

# This is how you would do it with an SQL query:

-- This query gets only the comments for a specific task_id.
-- The database quickly finds them using the 'task_id' index.
SELECT * FROM comments WHERE task_id = 123;

# And here’s how you do it in FastAPI using an async database library like sqlalchemy or tortoise-orm:

# Using a fake async database function
async def get_comments_for_task_from_db(task_id: int):
    # This function runs the SQL query above behind the scenes
    query = "SELECT * FROM comments WHERE task_id = :task_id"
    comments = await database.fetch_all(query, values={"task_id": task_id})
    return comments

# Then, in your endpoint, you replace steps 2 and 3 with:
task_comments = await get_comments_for_task_from_db(task_id)
______________________________________



# TASK FLOW (Use nested list structure)
list[dict{key, list[dict]}]
# FOCAL
remember the sorting logic later

ADD function (No attach file during prototyping)
-------------------
-Reeuired School(default = All Schools)
-Assigned acc(default = All Accounts) (dict)
-Due date(default = No due date)
-Title(required field)
-Description(optional field)
-Attach link(optional field)
-Comments (dict)

Click 'ASSIGN' to create task 

SORTING functions
------------------
- Sort task based on a specific range of date
- Incomplete can be computed based on due date

GET task submitters function
------------------
-List/Number of assigned persons to answer the task
-List/Number of submitted the task
-List/Number of not submitted the task
-List/Number of missing

UPDATE task function
------------------
-Return to update the task schema
-Just GET the existing info of the task and just make it editable

DELETE task
------------------
-Delete a specific task


# SCHOOL
remember the sorting logic later

POST a table for

GET task info
-------------------
-just display the task info(with additional status field)

UPDATE statut
-------------------
-school users can update the task status (would reflect as done in the focal)



# REMINDERS:
- work on past due date logic 
- file and avatars are tentatively unhandled
- soring logic
- return task submission data for frontend charts
- make a logic for when the school did not comply

- Update User name of Focal and School accounts once verified
- Need to change the datetime format passsed to frontend
- Task feature: If there is input in the schools selection, individual accounts selection will be disabled, and vice versa.
- Task feature: Assigning a task to all school, we will just get all verified school accounts i dthen pass it to the focal_services.account_assigned_status. Pass it as a list



# BUGS AND ADDED FEATURES
1. Update all statuses when a task or account is GET by task_id/user_id or GET all task/users - ADDED
2. modified_date for task update - ADDED
3. school_address - ADDED
4. new exception handlers added to app in main.py
5. move all fields to schema and just access them later. Do not create new fields



2. Refactoring the whole code 
3. Removing of unnecessary routes and functions
4. 
