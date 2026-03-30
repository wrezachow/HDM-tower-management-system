from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from datetime import datetime

from app.core.database import get_db
from app.models.models import Unit, Occupant, Payable, User, OccupancyStatus
from app.schemas.schemas import DashboardResponse, DashboardStats, OccupantResponse, PayableResponse
from app.routes.auth import get_current_user

router = APIRouter(prefix="/api/dashboard", tags=["dashboard"])


@router.get("/stats", response_model=DashboardStats)
async def get_stats(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    Get dashboard statistics
    """
    # Total and occupied units
    total_units = db.query(Unit).count()
    occupied_units = db.query(Unit).filter(
        Unit.occupancy_status.in_([OccupancyStatus.TENANT, OccupancyStatus.OWNER])
    ).count()
    vacant_units = total_units - occupied_units

    # Calculate occupancy rate
    occupancy_rate = (occupied_units / total_units * 100) if total_units > 0 else 0

    # Payable charges
    all_payables = db.query(Payable).all()
    total_pending = sum(p.service_charge for p in all_payables if not p.paid)
    total_paid = sum(p.service_charge for p in all_payables if p.paid)

    return DashboardStats(
        total_units=total_units,
        occupied_units=occupied_units,
        vacant_units=vacant_units,
        occupancy_rate=round(occupancy_rate, 2),
        total_pending_charges=total_pending,
        total_paid_charges=total_paid,
    )


@router.get("/summary", response_model=DashboardResponse)
async def get_summary(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    Get complete dashboard summary with stats and recent data
    """
    # Get stats
    total_units = db.query(Unit).count()
    occupied_units = db.query(Unit).filter(
        Unit.occupancy_status.in_([OccupancyStatus.TENANT, OccupancyStatus.OWNER])
    ).count()
    vacant_units = total_units - occupied_units
    occupancy_rate = (occupied_units / total_units * 100) if total_units > 0 else 0

    all_payables = db.query(Payable).all()
    total_pending = sum(p.service_charge for p in all_payables if not p.paid)
    total_paid = sum(p.service_charge for p in all_payables if p.paid)

    stats = DashboardStats(
        total_units=total_units,
        occupied_units=occupied_units,
        vacant_units=vacant_units,
        occupancy_rate=round(occupancy_rate, 2),
        total_pending_charges=total_pending,
        total_paid_charges=total_paid,
    )

    # Get recent occupants (last 10)
    recent_occupants = (
        db.query(Occupant)
        .order_by(Occupant.created_at.desc())
        .limit(10)
        .all()
    )
    occupants_response = [OccupantResponse.from_orm(o) for o in recent_occupants]

    # Get upcoming payables (unpaid, sorted by month)
    upcoming_payables = (
        db.query(Payable)
        .filter(Payable.paid == False)
        .order_by(Payable.month.desc())
        .limit(10)
        .all()
    )
    payables_response = [PayableResponse.from_orm(p) for p in upcoming_payables]

    return DashboardResponse(
        stats=stats,
        recent_occupants=occupants_response,
        upcoming_payables=payables_response,
    )


@router.get("/monthly-payables", response_model=dict)
async def get_monthly_payables(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    Get payables grouped by month with totals
    """
    payables = db.query(Payable).all()

    months_data = {}
    for payable in payables:
        if payable.month not in months_data:
            months_data[payable.month] = {
                "total_due": 0,
                "total_paid": 0,
                "pending_count": 0,
                "paid_count": 0,
            }

        months_data[payable.month]["total_due"] += payable.service_charge
        if payable.paid:
            months_data[payable.month]["total_paid"] += payable.service_charge
            months_data[payable.month]["paid_count"] += 1
        else:
            months_data[payable.month]["pending_count"] += 1

    return {
        "data": months_data,
        "summary": {
            "total_months": len(months_data),
            "total_due": sum(m["total_due"] for m in months_data.values()),
            "total_paid": sum(m["total_paid"] for m in months_data.values()),
        },
    }
