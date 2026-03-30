from sqlalchemy import Column, Integer, String, Float, Text, DateTime, Boolean, Enum, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
import enum
from app.core.database import Base


class UserRole(str, enum.Enum):
    """User role enumeration"""
    ADMIN = "admin"
    PROPERTY_MANAGER = "property_manager"
    VIEW_ONLY = "view_only"


class OccupancyStatus(str, enum.Enum):
    """Occupancy status enumeration"""
    OWNER = "Owner"
    TENANT = "Tenant"
    NONE = "None"


class User(Base):
    """User model for authentication and authorization"""
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(255), unique=True, index=True, nullable=False)
    full_name = Column(String(255))
    hashed_password = Column(String(255), nullable=False)
    role = Column(Enum(UserRole), default=UserRole.PROPERTY_MANAGER, nullable=False)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def __repr__(self):
        return f"<User(id={self.id}, email='{self.email}', role='{self.role}')>"


class Unit(Base):
    """Property unit model"""
    __tablename__ = "units"

    id = Column(Integer, primary_key=True, index=True)
    unit_no = Column(String(50), unique=True, index=True, nullable=False)
    unit_type = Column(String(100))  # e.g., "Duplex", "Standard"
    occupancy_status = Column(Enum(OccupancyStatus), default=OccupancyStatus.NONE)
    floor = Column(Integer)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    occupant = relationship("Occupant", back_populates="unit", uselist=False, cascade="all, delete-orphan")
    payables = relationship("Payable", back_populates="unit", cascade="all, delete-orphan")

    def __repr__(self):
        return f"<Unit(unit_no='{self.unit_no}', status='{self.occupancy_status}')>"


class Occupant(Base):
    """Tenant/occupant model"""
    __tablename__ = "occupants"

    id = Column(Integer, primary_key=True, index=True)
    unit_no = Column(String(50), ForeignKey("units.unit_no"), unique=True, index=True, nullable=False)
    occupied_by = Column(String(255), nullable=False)
    phone = Column(String(20))
    email = Column(String(255))
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    unit = relationship("Unit", back_populates="occupant")

    def __repr__(self):
        return f"<Occupant(unit_no='{self.unit_no}', occupied_by='{self.occupied_by}')>"


class Payable(Base):
    """Service charge/payable model"""
    __tablename__ = "payables"

    id = Column(Integer, primary_key=True, index=True)
    unit_no = Column(String(50), ForeignKey("units.unit_no"), index=True, nullable=False)
    month = Column(String(7), nullable=False)  # Format: MM-YYYY
    service_charge = Column(Float, nullable=False)
    paid = Column(Boolean, default=False)
    paid_date = Column(DateTime, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    unit = relationship("Unit", back_populates="payables")

    # Unique constraint: one charge per unit per month
    __table_args__ = (
        # This would be a unique constraint if SQLAlchemy supports it directly
        # For now, enforce in application logic
    )

    def __repr__(self):
        return f"<Payable(unit_no='{self.unit_no}', month='{self.month}', paid={self.paid})>"
