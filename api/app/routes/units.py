from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List, Optional

from app.core.database import get_db
from app.models.models import Unit, OccupancyStatus, User
from app.schemas.schemas import UnitResponse, UnitCreate, UnitUpdate
from app.routes.auth import get_current_user

router = APIRouter(prefix="/api/units", tags=["units"])


@router.get("", response_model=List[UnitResponse])
async def get_units(
    floor: Optional[int] = None,
    occupancy_status: Optional[str] = None,
    unit_type: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    Get all units with optional filters
    """
    query = db.query(Unit)

    if floor is not None:
        query = query.filter(Unit.floor == floor)

    if occupancy_status:
        try:
            status_enum = OccupancyStatus(occupancy_status)
            query = query.filter(Unit.occupancy_status == status_enum)
        except ValueError:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Invalid occupancy status. Must be one of: {', '.join([s.value for s in OccupancyStatus])}",
            )

    if unit_type:
        query = query.filter(Unit.unit_type == unit_type)

    units = query.all()
    return [UnitResponse.from_orm(u) for u in units]


@router.get("/{unit_no}", response_model=UnitResponse)
async def get_unit(
    unit_no: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    Get a specific unit by unit number
    """
    unit = db.query(Unit).filter(Unit.unit_no == unit_no).first()

    if not unit:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Unit {unit_no} not found",
        )

    return UnitResponse.from_orm(unit)


@router.post("", response_model=UnitResponse)
async def create_unit(
    unit: UnitCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    Create a new unit (admin only)
    """
    # Check permission
    if current_user.role.value != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only admins can create units",
        )

    # Check if unit already exists
    existing = db.query(Unit).filter(Unit.unit_no == unit.unit_no).first()
    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Unit {unit.unit_no} already exists",
        )

    db_unit = Unit(**unit.model_dump())
    db.add(db_unit)
    db.commit()
    db.refresh(db_unit)

    return UnitResponse.from_orm(db_unit)


@router.put("/{unit_no}", response_model=UnitResponse)
async def update_unit(
    unit_no: str,
    unit_update: UnitUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    Update a unit (admin or property_manager)
    """
    # Check permission
    if current_user.role.value not in ["admin", "property_manager"]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You don't have permission to update units",
        )

    unit = db.query(Unit).filter(Unit.unit_no == unit_no).first()
    if not unit:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Unit {unit_no} not found",
        )

    update_data = unit_update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(unit, key, value)

    db.commit()
    db.refresh(unit)

    return UnitResponse.from_orm(unit)


@router.delete("/{unit_no}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_unit(
    unit_no: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    Delete a unit (admin only)
    """
    # Check permission
    if current_user.role.value != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only admins can delete units",
        )

    unit = db.query(Unit).filter(Unit.unit_no == unit_no).first()
    if not unit:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Unit {unit_no} not found",
        )

    db.delete(unit)
    db.commit()

    return None
