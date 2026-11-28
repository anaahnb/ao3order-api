from fastapi import Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from app.core.database import supabase

bearer = HTTPBearer()


def current_user_id(creds: HTTPAuthorizationCredentials = Depends(bearer)) -> str:
    try:
        return supabase.auth.get_user(creds.credentials).user.id
    except Exception:
        raise HTTPException(status_code=401, detail="Token inválido ou expirado")
