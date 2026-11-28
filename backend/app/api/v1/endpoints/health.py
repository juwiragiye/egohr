from fastapi import APIRouter

router = APIRouter(tags=["Health"])


@router.get("/health", tags=["Health"])
def health_check():
    return {"status": "healthy"}
