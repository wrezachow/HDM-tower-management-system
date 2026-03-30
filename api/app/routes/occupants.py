from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.core.database import get_db
from app.models.models import Occupant, Unit, User
from app.schemas.schemas import OccupantResponse, OccupantCreate, OccupantUpdate
from app.routes.auth import get_current_user

router = APIRouter(prefix="/api/occupants", tags=["occupants"])


@router.get("", response_model=List[OccupantResponse])
async def get_occupants(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    Get all occupants/tenants
    """
    occupants = db.query(Occupant).all()
    return [OccupantResponse.from_orm(o) for o in occupants]


@router.get("/{unit_no}", response_model=OccupantResponse)
async def get_occupant(
    unit_no: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    Get occupant for a specific unit
    """
    occupant = db.query(Occupant).filter(Occupant.unit_no == unit_no).first()

    if not occupant:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"No occupant found for unit {unit_no}",
        )

    return OccupantResponse.from_orm(occupant)


@router.post("", response_model=OccupantResponse)
async def create_occupant(
    occupant: OccupantCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    Add a new occupant/tenant (property_manager or admin only)
    """
    # Check permission
    if current_user.role.value not in ["admin", "property_manager"]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You don't have permission to add occupants",
        )

    # Verify unit exists
    unit = db.query(Unit).filter(Unit.unit_no == occupant.unit_no).first()
    if not unit:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Unit {occupant.unit_no} does not exist",
        )

    # Check if occupant already exists for this unit
    existing = db.query(Occupant).filter(Occupant.unit_no == occupant.unit_no).first()
    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Unit {occupant.unit_no} already has an occupant",
        )

    db_occupant = Occupant(**occupant.model_dump())
    db.add(db_occupant)
    db.commit()
    db.refresh(db_occupant)

    return OccupantResponse.from_orm(db_occupant)


@router.put("/{unit_no}", response_model=OccupantResponse)
async def update_occupant(
    unit_no: str,
    occupant_update: OccupantUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    Update occupant information (property_manager or admin)
    """
    # Check permission
    if current_user.role.value not in ["admin", "property_manager"]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You don't have permission to update occupants",
        )

    occupant = db.query(Occupant).filter(Occupant.unit_no == unit_no).first()
    if not occupant:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"No occupant found for unit {unit_no}",
        )

    update_data = occupant_update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(occupant, key, value)

    db.commit()
    db.refresh(occupant)

    return OccupantResponse.from_orm(occupant)


@router.delete("/{unit_no}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_occupant(
    unit_no: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    Remove an occupant from a unit (admin only)
    """
    # Check permission
    if current_user.role.value != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only admins can delete occupants",
        )

    occupant = db.query(Occupant).filter(Occupant.unit_no == unit_no).first()
    if not occupant:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"No occupant found for unit {unit_no}",
        )

    db.delete(occupant)
    db.commit()

    return None
