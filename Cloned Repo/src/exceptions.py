from fastapi import HTTPException, status

# *Custom Exception Classes
class ExceptionRaised(HTTPException):
    def __init__(
            self,
            status_code: int = status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail: str = "Internal server error",
            error: Exception = None
        ):
    
        if error:
            detail += f": {str(error)}"

        super().__init__(status_code=status_code, detail=detail)


class ExceptionDict:
    def __init__(self):
        self.exceptions_class = {
            "AccountNotFound": ExceptionRaised,
            "AccountNotVerified": ExceptionRaised,
            "AccountRegistrationFailed": ExceptionRaised,
            "NotAcceptable": ExceptionRaised,
            "SchoolNotFound": ExceptionRaised,
            "SectionNotFound": ExceptionRaised,
            "InvalidCredentials": ExceptionRaised,
            "UpdateFailed": ExceptionRaised,
            "NoTaskFound": ExceptionRaised,
            "NoCommentFound": ExceptionRaised,
            "CommentCreationFailed": ExceptionRaised,
            "RetrievingTasksFailed": ExceptionRaised,
        }

        self.exceptions_details = {
            "AccountNotFound": lambda: ExceptionRaised(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Account/s not found"
            ),
            "AccountNotVerified": lambda: ExceptionRaised(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Account/s not found. Account might not be vefrified"
            ),
            "AccountRegistrationFailed": lambda: ExceptionRaised(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Account registration failed"
            ),
            "NotAcceptable": lambda: ExceptionRaised(status_code=status.HTTP_406_NOT_ACCEPTABLE,
            detail="No valid field/s provided for update"
            ),
            "SchoolNotFound": lambda: ExceptionRaised(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="School not found"
            ),
            "SectionNotFound": lambda: ExceptionRaised(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Section not found"
            ),
            "InvalidCredentials": lambda: ExceptionRaised(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Invalid email or password"
            ),
            "UpdateFailed": lambda: ExceptionRaised(
                detail="Failed to update account"
            ),
            "NoTaskFound": lambda: ExceptionRaised(
                detail="No task found"
            ),
            "NoCommentFound": lambda: ExceptionRaised(
                detail="No Comments found"
            ),
            "TaskUpdateFailed": lambda: ExceptionRaised(
                detail="Task update failed"
            ),
            "CommentCreationFailed": lambda: ExceptionRaised(
                detail="Comment post failed"
            ),
            "RetrievingTasksFailed": lambda: ExceptionRaised(
                detail="Retrieving tasks from database failed"
            )
        }
    
    def get(self, name: str):
        return self.exceptions_details[name]()
    
    def get_class(self, name: str):
        return self.exceptions_class[name]
