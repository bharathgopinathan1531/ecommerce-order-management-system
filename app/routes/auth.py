from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def test_auth():
    return {"message": "Auth Route Working"}

router = APIRouter()

@router.post("/register")
def register():
    return {"message": "register working"}