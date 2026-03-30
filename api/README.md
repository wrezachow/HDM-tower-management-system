# HDM Tower Management System - Backend API

A modern REST API built with **FastAPI** and **PostgreSQL** for property management.

## Features

- 🔐 JWT-based authentication
- 👥 Role-based access control (Admin, Property Manager, View Only)
- 🏢 Unit management (add, edit, delete, view)
- 👤 Tenant/occupant management
- 💰 Service charge management
- 📊 Dashboard with statistics
- 📚 Auto-generated API documentation (Swagger UI)
- 🌐 CORS enabled for frontend integration

## Prerequisites

- Python 3.8+
- PostgreSQL 12+ (running locally or on cloud)
- pip or poetry for dependency management

## Setup & Installation

### 1. Create Virtual Environment

```bash
cd api
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure Database

Update `.env` file with your PostgreSQL connection details:

```env
DATABASE_URL=postgresql://username:password@localhost:5432/hdm_tower
JWT_SECRET_KEY=your-secret-key-change-this
```

For local development with Docker:

```bash
# Start PostgreSQL using Docker
docker run --name hdm-postgres -e POSTGRES_PASSWORD=postgres -d -p 5432:5432 postgres:15
```

### 4. Initialize Database

```bash
python3 init_db.py
```

This will:
- Create all database tables
- Create sample test users
- Create sample units

**Test Users:**
- Admin: `admin@hdm.local` / `admin123456`
- Property Manager: `manager@hdm.local` / `manager123456`
- Viewer: `viewer@hdm.local` / `viewer123456`

## Running the Application

### Development Mode

```bash
python3 -m uvicorn app.main:app --reload
```

Server will start at: `http://localhost:8000`

### Production Mode

```bash
python3 -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 4
```

## API Documentation

Once the server is running, visit:

- **Swagger UI (Interactive):** http://localhost:8000/docs
- **ReDoc (Alternative):** http://localhost:8000/redoc
- **OpenAPI Schema:** http://localhost:8000/openapi.json

## API Endpoints

### Authentication

```
POST   /api/auth/login          - Login and get JWT token
POST   /api/auth/register       - Register new user (admin only)
GET    /api/auth/me             - Get current user info
POST   /api/auth/logout         - Logout
```

### Units

```
GET    /api/units               - List all units (with filters)
GET    /api/units/{unit_no}     - Get specific unit
POST   /api/units               - Create unit (admin only)
PUT    /api/units/{unit_no}     - Update unit (admin/manager)
DELETE /api/units/{unit_no}     - Delete unit (admin only)
```

### Occupants/Tenants

```
GET    /api/occupants           - List all occupants
GET    /api/occupants/{unit_no} - Get occupant for unit
POST   /api/occupants           - Add new occupant (manager/admin)
PUT    /api/occupants/{unit_no} - Update occupant (manager/admin)
DELETE /api/occupants/{unit_no} - Remove occupant (admin only)
```

### Service Charges/Payables

```
GET    /api/payables                    - List payables (with filters)
GET    /api/payables/{unit_no}          - Get payables for unit
POST   /api/payables                    - Create payable (manager/admin)
POST   /api/payables/auto-add/{month}   - Auto-add payables (admin only)
PUT    /api/payables/{unit_no}/{month}  - Update payable status (manager/admin)
DELETE /api/payables/{unit_no}/{month}  - Delete payable (admin only)
```

### Dashboard

```
GET    /api/dashboard/stats             - Get statistics
GET    /api/dashboard/summary           - Get complete summary
GET    /api/dashboard/monthly-payables  - Get monthly breakdown
```

## Authentication

All protected endpoints require a Bearer token in the `Authorization` header:

```
Authorization: Bearer <your_jwt_token>
```

### Getting a Token

```bash
curl -X POST "http://localhost:8000/api/auth/login" \
  -H "Content-Type: application/json" \
  -d '{"email": "admin@hdm.local", "password": "admin123456"}'
```

Response:
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer",
  "user": {
    "id": 1,
    "email": "admin@hdm.local",
    "full_name": "Admin User",
    "role": "admin"
  }
}
```

## Role-Based Permissions

| Endpoint | Admin | Manager | Viewer |
|----------|-------|---------|--------|
| View units/occupants | ✅ | ✅ | ✅ |
| Create/update units | ✅ | ✅ | ❌ |
| Delete units | ✅ | ❌ | ❌ |
| Add/update occupants | ✅ | ✅ | ❌ |
| Delete occupants | ✅ | ❌ | ❌ |
| View payables | ✅ | ✅ | ✅ |
| Create/update payables | ✅ | ✅ | ❌ |
| Auto-add payables | ✅ | ❌ | ❌ |
| Manage users | ✅ | ❌ | ❌ |

## Testing with Postman

1. Import the collection or use the examples below
2. Login to get a token
3. Add the token to the "Authorization" tab as a Bearer token
4. Make requests to other endpoints

## Project Structure

```
api/
├── app/
│   ├── core/           # Configuration, database, security
│   ├── models/         # SQLAlchemy ORM models
│   ├── schemas/        # Pydantic request/response models
│   ├── routes/         # API endpoint handlers
│   └── main.py         # FastAPI application entry point
├── init_db.py          # Database initialization script
├── requirements.txt    # Python dependencies
├── .env                # Environment variables (local)
├── .env.example        # Example environment variables
└── README.md           # This file
```

## Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `DATABASE_URL` | PostgreSQL connection string | Required |
| `JWT_SECRET_KEY` | Secret key for JWT tokens | Change in production |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Token expiration time | 1440 (24 hours) |
| `DEBUG` | Enable debug mode | True (False in production) |
| `ENVIRONMENT` | Deployment environment | development |
| `ALLOWED_ORIGINS` | CORS allowed origins | localhost:3000, localhost:8000 |

## Development

### Adding New Endpoints

1. Create a new router in `app/routes/`
2. Add Pydantic schemas in `app/schemas/schemas.py`
3. Include the router in `app/main.py`

### Database Migrations

For schema changes, use Alembic:

```bash
# Create a migration
alembic revision --autogenerate -m "Description of change"

# Apply migrations
alembic upgrade head
```

## Troubleshooting

### Database Connection Error
- Ensure PostgreSQL is running
- Check `DATABASE_URL` in `.env`
- Verify database exists: `createdb hdm_tower`

### Port Already in Use
```bash
# Change port in command
python3 -m uvicorn app.main:app --port 8001 --reload
```

### Import Errors
- Ensure you're in the virtual environment
- Run: `pip install -r requirements.txt`

## Security Notes

⚠️ **For Production:**
- Change `JWT_SECRET_KEY` to a strong random value
- Set `DEBUG=False`
- Use environment-specific `.env` files
- Implement HTTPS
- Add rate limiting
- Use stronger password requirements
- Implement email verification

## License

This project is part of the HDM Tower Management System.

## Support

For issues or questions, please create an issue on GitHub.
