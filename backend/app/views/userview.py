from fastapi import APIRouter, HTTPException, Response, Cookie, Depends, Body
from typing import Optional
from ..base.user import CreateUserRequest, LoginRequest
from ..base.usercontext import UserContext
from ..services.userservice import UserService
from pymongo.errors import PyMongoError
from ..base.settings import settings, SECRET_KEY, ALG
import jwt
from datetime import datetime, timezone, timedelta
from ..utils.jwt_required import jwt_required

router = APIRouter()

@router.post("/register")
def register(payload: CreateUserRequest):
    try:
        user = UserService.get_user_by_username(payload.login.username)
        if user is not None:
            raise HTTPException(
                status_code=400,
                detail="Username already exist."
            )

        userid = UserService.create_user(payload=payload)
        return {"message": f"User {userid} has been created."}
    
    except PyMongoError:
        raise HTTPException(
            status_code=500,
            detail="Database error while creating user."
        )

    except HTTPException:
        raise 

    except Exception as ex:
        raise HTTPException(
            status_code=500,
            detail=f"Unexpected error. {ex}"
        )


@router.post("/login")
def login(payload: LoginRequest, response: Response):
    try:
        user = UserService.get_user_by_username_and_pass(loginPayload=payload)
        if user is None:
            raise HTTPException(
                status_code=400,
                detail="Username and password doesn't match."
            )

        print(user)

        store = user.get("store")
        storeid = store.get("_id") if store else None
             
        xs = jwt.encode({
            "userid": user["_id"],
            "storeid": storeid,
            "role": user["role"],
            "exp": datetime.now(timezone.utc) + timedelta(days=1)
        }, key=SECRET_KEY, algorithm=ALG)

        response.set_cookie(
        key='xs',
        value=xs,  
        httponly=not settings.DEBUG,
        secure=not settings.DEBUG,
        domain="" if settings.DEBUG else settings.DOMAIN,
        samesite="Lax" if settings.DEBUG else "None",
        max_age=60 * 60 * 24,  # 1 day
        expires=datetime.now(timezone.utc) + timedelta(days=1),
        )

        return {"message": "Login successful", "user": {"userid": user["_id"], "role": user["role"], "store":storeid}}

    except PyMongoError:
        raise HTTPException(
            status_code=500,
            detail="Database error while logging in user."
        )

    except HTTPException:
        raise

    except Exception as ex:
        raise HTTPException(
            status_code=500,
            detail=f"Unexpected error. {ex}"
        )

@router.get("/authuser")
def authUser(uctx:UserContext = Depends(jwt_required)):
    try:
        user = UserService.get_user_by_userid(userid=uctx.userid)
        if user is None:
            raise HTTPException(
                status_code=400,
                detail=f"Cannot find user."
            )
        return uctx
    except PyMongoError:
        pass
    except HTTPException:
        raise
    except Exception as ex:
        raise HTTPException(
            status_code=500,
            detail=f"Unexpected error. {ex}"
        )


@router.get("/logout")
def logout(response: Response, uctx: UserContext=Depends(jwt_required)):
    response.set_cookie(
        key='xs',
        value="",
        httponly=not settings.DEBUG,
        secure=not settings.DEBUG,
        domain="" if settings.DEBUG else settings.DOMAIN,
        samesite="Lax" if settings.DEBUG else "None",
        max_age=0,
        expires=datetime.now(timezone.utc)
    )
    return {"message": f"Successfully logged out user {uctx.userid}."}