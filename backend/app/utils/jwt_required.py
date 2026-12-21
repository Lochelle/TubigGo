from fastapi import Cookie, HTTPException
from ..base.settings import SECRET_KEY, ALG
import jwt
from jwt import InvalidTokenError
from ..base.usercontext import UserContext

def jwt_required(xs: str=Cookie(None, include_in_schema=False)):
    try:
        payload = jwt.decode(xs, SECRET_KEY, algorithms=[ALG])
        user = UserContext(userid=payload['userid'], role=payload['role'], storeid=payload['storeid'])
        return user
    
    except InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token.")
    except Exception as ex:
        raise HTTPException(status_code=400, detail=f"Something went wrong decoding the token.\n{ex}")