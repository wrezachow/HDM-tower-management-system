from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List
from datetime import datetime
from app.models.models import UserRole, OccupancyStatus


# ============ Authentication Schemas ============

class LoginRequest(BaseModel):
    """Login request payload"""
    email: EmailStr
    password: str = Field(..., min_length=6)


class LoginResponse(BaseModel):
    """Login response with token"""
    access_token: str
    token_type: str = "bearer"
    user: "UserResponse"


class TokenData(BaseModel):
    """JWT token data"""
    email: Optional[str] = None
    user_id: Optional[int] = None


# ============ User Schemas ============

class UserBase(BaseModel):
    """Base user schema"""
    email: EmailStr
    full_name: Optional[str] = None
    role: UserRole = UserRole.PROPERTY_MANAGER
    is_active: bool = True


class UserCreate(UserBase):
    """User creation schema"""
    password: str = Field(..., min_length=8)


class UserUpdate(BaseModel):
    """User update schema"""
    full_name: Optional[str] = None
    role: Optional[UserRole] = None
    is_active: Optional[bool] = None
    password: Optional[str] = Field(None, min_length=8)


class UserResponse(UserBase):
    """User response schema"""
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


# ============ Unit Schemas ============

class UnitBase(BaseModel):
    """Base unit schema"""
    unit_no: str = Field(..., min_length=1, max_length=50)
    unit_type: Optional[str] = None
    occupancy_status: OccupancyStatus = OccupancyStatus.NONE
    floor: Optional[int] = None


class UnitCreate(UnitBase):
    """Unit creation schema"""
    pass


class UnitUpdate(BaseModel):
    """Unit update schema"""
    unit_type: Optional[str] = None
    occupancy_status: Optional[OccupancyStatus] = None
    floor: Optional[int] = None


class UnitResponse(UnitBase):
    """Unit response schema"""
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


# ============ Occupant Schemas ============

class OccupantBase(BaseModel):
    """Base occupant schema"""
    unit_no: str = Field(..., min_length=1, max_length=50)
    occupied_by: str = Field(..., min_length=1, max_length=255)
    phone: Optional[str] = None
    email: Optional[EmailStr] = None


class OccupantCreate(OccupantBase):
    """Occupant creation schema"""
    pass


class OccupantUpdate(BaseModel):
    """Occupant update schema"""
    occupied_by: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[EmailStr] = None


class OccupantResponse(OccupantBase):
    """Occupant response schema"""
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


# ============ Payable Schemas ============

class PayableBase(BaseModel):
    """Base payable schema"""
    unit_no: str = Field(..., min_length=1, max_length=50)
    month: str = Field(..., regex=r"^\d{2}-\d{4}$")  # MM-YYYY format
    service_charge: float = Field(..., gt=0)
    paid: bool = False


class PayableCreate(PayableBase):
    """Payable creation schema"""
    pass


class PayableUpdate(BaseModel):
    """Payable update schema"""
    paid: bool
    paid_date: Optional[datetime] = None


class PayableResponse(PayableBase):
    """Payable response schema"""
    id: int
    paid_date: Optional[datetime] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


# ============ Dashboard Schemas ============

class DashboardStats(BaseModel):
    """Dashboard statistics"""
    total_units: int
    occupied_units: int
    vacant_units: int
    total_pending_charges: float
    total_paid_charges: float
    occupancy_rate: float  # percentage


class PayableStats(BaseModel):
    """Payable statistics by month"""
    month: str
    total_due: float
    total_paid: float
    pending: int
    paid: int


class DashboardResponse(BaseModel):
    """Complete dashboard response"""
    stats: DashboardStats
    recent_occupants: List[OccupantResponse]
    upcoming_payables: List[PayableResponse]


# ============ Error Schemas ============

class ErrorResponse(BaseModel):
    """Error response schema"""
    detail: str
    error_code: Optional[str] = None
