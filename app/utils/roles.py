from fastapi import Depends, HTTPException
from app.utils.jwt_handler import get_current_user

def admin_required(user=Depends(get_current_user)):
    if user["role"] != "admin":
        raise HTTPException(
            status_code=403,
            detail="Admin access required"
        )
    return user


def customer_required(user=Depends(get_current_user)):
    if user["role"] != "customer":
        raise HTTPException(
            status_code=403,
            detail="Customer access required"
        )
    return user