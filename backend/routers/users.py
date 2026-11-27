from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

try:
    from backend.database import get_db
    from backend.models import User
    from backend.schemas import UserResponse, UserRoleUpdate
    from backend.security import require_admin
except ImportError:
    from database import get_db
    from models import User
    from schemas import UserResponse, UserRoleUpdate
    from security import require_admin

router = APIRouter(prefix="/api/users", tags=["Users (Admin)"])


@router.get("", response_model=list[UserResponse])
def get_all_users(
    db: Session = Depends(get_db),
    admin_user: User = Depends(require_admin),
):
    users = db.scalars(select(User).order_by(User.id.asc())).all()
    return users


@router.put("/{user_id}/role", response_model=UserResponse)
def update_user_role(
    user_id: int,
    role_in: UserRoleUpdate,
    db: Session = Depends(get_db),
    admin_user: User = Depends(require_admin),
):
    target_user = db.get(User, user_id)
    if not target_user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found",
        )

    if target_user.id == admin_user.id and role_in.role != "admin":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Cannot demote your own administrator account",
        )

    target_user.role = role_in.role
    db.commit()
    db.refresh(target_user)
    return target_user

