from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List, Optional
import re

from app.core.database import get_db
from app.models.models import Payable, Unit, User, OccupancyStatus
from app.schemas.schemas import PayableResponse, PayableCreate, PayableUpdate
from app.routes.auth import get_current_user

router = APIRouter(prefix="/api/payables", tags=["payables"])


def validate_month_format(month: str) -> bool:
    """Validate month format MM-YYYY"""
    pattern = r"^\d{2}-\d{4}$"
    return bool(re.match(pattern, month))


def get_unit_service_charge(db: Session, unit_no: str) -> float:
    """Get default service charge based on unit type"""
    unit = db.query(Unit).filter(Unit.unit_no == unit_no).first()
    if not unit:
        return 5000.0  # Default charge for standard units

    # Duplex units: 7000, Standard: 5000
    return 7000.0 if unit.unit_type == "Duplex" else 5000.0


@router.get("", response_model=List[PayableResponse])
async def get_payables(
    unit_no: Optional[str] = None,
    month: Optional[str] = None,
    paid: Optional[bool] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    Get payables with optional filters
    """
    query = db.query(Payable)

    if unit_no:
        query = query.filter(Payable.unit_no == unit_no)

    if month:
        if not validate_month_format(month):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Month must be in MM-YYYY format",
            )
        query = query.filter(Payable.month == month)

    if paid is not None:
        query = query.filter(Payable.paid == paid)

    payables = query.all()
    return [PayableResponse.from_orm(p) for p in payables]


@router.get("/{unit_no}", response_model=List[PayableResponse])
async def get_unit_payables(
    unit_no: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    Get all payables for a specific unit
    """
    # Verify unit exists
    unit = db.query(Unit).filter(Unit.unit_no == unit_no).first()
    if not unit:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Unit {unit_no} not found",
        )

    payables = db.query(Payable).filter(Payable.unit_no == unit_no).all()
    return [PayableResponse.from_orm(p) for p in payables]


@router.post("", response_model=PayableResponse)
async def create_payable(
    payable: PayableCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    Create a new payable charge (property_manager or admin)
    """
    # Check permission
    if current_user.role.value not in ["admin", "property_manager"]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You don't have permission to create payables",
        )

    # Validate month format
    if not validate_month_format(payable.month):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Month must be in MM-YYYY format",
        )

    # Verify unit exists
    unit = db.query(Unit).filter(Unit.unit_no == payable.unit_no).first()
    if not unit:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Unit {payable.unit_no} does not exist",
        )

    # Check if payable already exists for this unit/month
    existing = (
        db.query(Payable)
        .filter(Payable.unit_no == payable.unit_no, Payable.month == payable.month)
        .first()
    )
    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Payable for unit {payable.unit_no} in {payable.month} already exists",
        )

    db_payable = Payable(**payable.model_dump())
    db.add(db_payable)
    db.commit()
    db.refresh(db_payable)

    return PayableResponse.from_orm(db_payable)


@router.post("/auto-add/{month}")
async def auto_add_payables(
    month: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    Automatically add payables for all occupied units in a specific month
    """
    # Check permission
    if current_user.role.value != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only admins can use auto-add",
        )

    # Validate month format
    if not validate_month_format(month):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Month must be in MM-YYYY format",
        )

    # Get all occupied units
    occupied_units = db.query(Unit).filter(
        Unit.occupancy_status.in_([OccupancyStatus.TENANT, OccupancyStatus.OWNER])
    ).all()

    created_count = 0
    skipped_count = 0

    for unit in occupied_units:
        # Check if payable already exists
        existing = (
            db.query(Payable)
            .filter(Payable.unit_no == unit.unit_no, Payable.month == month)
            .first()
        )

        if not existing:
            service_charge = get_unit_service_charge(db, unit.unit_no)
            payable = Payable(
                unit_no=unit.unit_no,
                month=month,
                service_charge=service_charge,
                paid=False,
            )
            db.add(payable)
            created_count += 1
        else:
            skipped_count += 1

    db.commit()

    return {
        "message": "Auto-add completed",
        "created": created_count,
        "skipped": skipped_count,
        "total_units": len(occupied_units),
    }


@router.put("/{unit_no}/{month}", response_model=PayableResponse)
async def update_payable(
    unit_no: str,
    month: str,
    payable_update: PayableUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    Update a payable (mark as paid, etc.) - property_manager or admin
    """
    # Check permission
    if current_user.role.value not in ["admin", "property_manager"]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You don't have permission to update payables",
        )

    # Validate month format
    if not validate_month_format(month):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Month must be in MM-YYYY format",
        )

    payable = (
        db.query(Payable)
        .filter(Payable.unit_no == unit_no, Payable.month == month)
        .first()
    )

    if not payable:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Payable for unit {unit_no} in {month} not found",
        )

    update_data = payable_update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(payable, key, value)

    db.commit()
    db.refresh(payable)

    return PayableResponse.from_orm(payable)


@router.delete("/{unit_no}/{month}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_payable(
    unit_no: str,
    month: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    Delete a payable (admin only)
    """
    # Check permission
    if current_user.role.value != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only admins can delete payables",
        )

    # Validate month format
    if not validate_month_format(month):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Month must be in MM-YYYY format",
        )

    payable = (
        db.query(Payable)
        .filter(Payable.unit_no == unit_no, Payable.month == month)
        .first()
    )

    if not payable:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Payable for unit {unit_no} in {month} not found",
        )

    db.delete(payable)
    db.commit()

    return None
