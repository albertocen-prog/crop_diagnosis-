from fastapi import Depends, Header, HTTPException

import jwt
from jwt import InvalidTokenError

from app.core.config import get_settings


async def get_current_identity(authorization: str | None = Header(default=None)) -> dict:
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Authentication required")

    token = authorization.removeprefix("Bearer ").strip()
    try:
        payload = jwt.decode(token, get_settings().jwt_secret, algorithms=["HS256"])
        subject = payload.get("sub")
        roles = payload.get("roles", [])
        if not subject:
            raise HTTPException(status_code=401, detail="Invalid token")
        return {"subject": subject, "roles": roles}
    except InvalidTokenError as exc:
        raise HTTPException(status_code=401, detail="Invalid or expired token") from exc


def require_role(*allowed_roles: str):
    async def dependency(identity: dict = Depends(get_current_identity)) -> dict:
        if not set(identity["roles"]).intersection(allowed_roles):
            raise HTTPException(status_code=403, detail="Insufficient permissions")
        return identity

    return dependency
