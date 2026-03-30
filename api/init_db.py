#!/usr/bin/env python3
"""
Initialize database with sample data and admin user
Run this script once to set up the database for development
"""

import os
import sys
from datetime import datetime

# Add the api directory to Python path
sys.path.insert(0, os.path.dirname(__file__))

from app.core.database import engine, Base, SessionLocal
from app.core.security import hash_password
from app.models.models import User, Unit, OccupancyStatus, UserRole

# Create all tables
print("Creating database tables...")
Base.metadata.create_all(bind=engine)
print("✓ Tables created")

# Get database session
db = SessionLocal()

try:
    # Create admin user
    admin_user = User(
        email="admin@hdm.local",
        full_name="Admin User",
        hashed_password=hash_password("admin123456"),  # Change in production!
        role=UserRole.ADMIN,
        is_active=True,
    )
    db.add(admin_user)
    db.commit()
    print("✓ Admin user created (email: admin@hdm.local, password: admin123456)")

    # Create property manager user
    pm_user = User(
        email="manager@hdm.local",
        full_name="Property Manager",
        hashed_password=hash_password("manager123456"),  # Change in production!
        role=UserRole.PROPERTY_MANAGER,
        is_active=True,
    )
    db.add(pm_user)
    db.commit()
    print("✓ Property manager user created (email: manager@hdm.local, password: manager123456)")

    # Create view-only user
    viewer_user = User(
        email="viewer@hdm.local",
        full_name="View Only User",
        hashed_password=hash_password("viewer123456"),  # Change in production!
        role=UserRole.VIEW_ONLY,
        is_active=True,
    )
    db.add(viewer_user)
    db.commit()
    print("✓ View-only user created (email: viewer@hdm.local, password: viewer123456)")

    # Create sample units (mimicking the original structure)
    sample_units = [
        ("A1", "Standard", OccupancyStatus.NONE, 1),
        ("A2", "Duplex", OccupancyStatus.TENANT, 1),
        ("A3", "Standard", OccupancyStatus.OWNER, 1),
        ("B1", "Standard", OccupancyStatus.NONE, 2),
        ("B2", "Duplex", OccupancyStatus.TENANT, 2),
        ("B3", "Duplex", OccupancyStatus.TENANT, 2),
        ("B4", "Standard", OccupancyStatus.NONE, 2),
        ("C1", "Standard", OccupancyStatus.TENANT, 3),
        ("C2", "Duplex", OccupancyStatus.NONE, 3),
        ("D1", "Standard", OccupancyStatus.OWNER, 4),
        ("D2", "Duplex", OccupancyStatus.TENANT, 4),
    ]

    for unit_no, unit_type, occupancy, floor in sample_units:
        unit = Unit(
            unit_no=unit_no,
            unit_type=unit_type,
            occupancy_status=occupancy,
            floor=floor,
        )
        db.add(unit)

    db.commit()
    print(f"✓ Created {len(sample_units)} sample units")

    print("\n✅ Database initialization complete!")
    print("\nTest credentials:")
    print("  Admin:     admin@hdm.local / admin123456")
    print("  Manager:   manager@hdm.local / manager123456")
    print("  Viewer:    viewer@hdm.local / viewer123456")

except Exception as e:
    print(f"❌ Error during initialization: {e}")
    db.rollback()
    sys.exit(1)
finally:
    db.close()
