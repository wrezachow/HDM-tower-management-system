# HDM Tower Management System

A complete property management solution for Hajee Dudu Meah Tower with cloud-accessible web and mobile interface.

**Latest Version:** Complete modern web platform with REST API, role-based authentication, and PWA support for mobile access.

## 🎯 What It Does

### Core Features
- ✅ **Manage Tenants** - Add, edit, remove tenant information
- ✅ **Service Charges** - Track and manage monthly service charges
- ✅ **Unit Management** - Manage property units and occupancy
- ✅ **Dashboard** - Real-time statistics and overview
- ✅ **Reporting** - View pending and paid charges by month
- ✅ **Role-Based Access** - Admin, Manager, and Viewer roles

### Technical Features
- ✅ **REST API** - Full-featured Python FastAPI backend
- ✅ **Web Interface** - Modern React PWA (works on phones)
- ✅ **Cloud Ready** - Deploy to Render, Railway, or any cloud
- ✅ **Mobile Friendly** - Fully responsive design
- ✅ **Offline Support** - Service worker for offline capabilities
- ✅ **Secure Authentication** - JWT tokens with role-based access
- ✅ **100% Open Source** - All free, all customizable

## 🚀 Quick Start (5 minutes)

### Prerequisites
- Python 3.8+, Node.js 16+, PostgreSQL 12+

### Local Setup

```bash
# 1. Clone and navigate
git clone <repo-url>
cd HDM-tower-management-system

# 2. Start PostgreSQL (using Docker)
docker run --name hdm-postgres -e POSTGRES_PASSWORD=postgres -d -p 5432:5432 postgres:15

# 3. Backend (Terminal 1)
cd api
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python3 init_db.py
python3 -m uvicorn app.main:app --reload

# 4. Frontend (Terminal 2)
cd web
npm install
npm run dev
```

**Access at:** http://localhost:3000

**Test Credentials:**
- Admin: `admin@hdm.local` / `admin123456`
- Manager: `manager@hdm.local` / `manager123456`
- Viewer: `viewer@hdm.local` / `viewer123456`

## 📁 Project Structure

```
├── api/          # Python FastAPI REST API
├── web/          # React PWA Frontend
└── app/          # Original Python CLI (legacy)
```

## 🏗️ Technology Stack

| Layer | Technology |
|-------|-----------|
| **Frontend** | React 18, Tailwind CSS, Vite |
| **Backend** | Python FastAPI, SQLAlchemy |
| **Database** | PostgreSQL |
| **Auth** | JWT tokens, bcrypt |
| **Deployment** | Render, Railway (free tier) |
| **Package Mgmt** | npm (frontend), pip (backend) |

## 📚 Documentation

- **[Full README](./README_FULL.md)** - Complete documentation
- **[Backend Setup](./api/README.md)** - API configuration and usage
- **[Frontend Setup](./web/README.md)** - Web app configuration
- **[API Docs](http://localhost:8000/docs)** - Interactive API documentation

## 🔐 User Roles & Permissions

| Feature | Admin | Manager | Viewer |
|---------|-------|---------|--------|
| View Dashboard | ✅ | ✅ | ✅ |
| Manage Tenants | ✅ | ✅ | ❌ |
| Manage Units | ✅ | ✅ | ❌ |
| Manage Charges | ✅ | ✅ | ❌ |
| Auto-add Charges | ✅ | ❌ | ❌ |
| Manage Users | ✅ | ❌ | ❌ |

## 📱 Mobile Access

Open http://localhost:3000 on your Android phone:
1. Tap menu → "Install app"
2. App appears on home screen like native app
3. Works offline with service worker

## 🚢 Deploy to Cloud

### Render (Free)

```bash
git push origin main  # Push to GitHub
```

Then in Render dashboard:
1. New → Web Service (Backend)
2. New → PostgreSQL (Database)
3. New → Static Site (Frontend)

See [Full Deployment Guide](./api/README.md#deployment) for details.

## 🧪 API Endpoints

All endpoints require JWT token. See http://localhost:8000/docs for interactive docs.

**Authentication:**
- `POST /api/auth/login` - Get token
- `GET /api/auth/me` - Get current user

**Tenants:**
- `GET/POST /api/occupants` - List/add tenants
- `PUT/DELETE /api/occupants/{unit_no}` - Edit/remove tenant

**Units:**
- `GET/POST /api/units` - List/add units
- `PUT/DELETE /api/units/{unit_no}` - Edit/remove unit

**Service Charges:**
- `GET/POST /api/payables` - List/add charges
- `PUT/DELETE /api/payables/{unit}/{month}` - Edit/remove charge
- `POST /api/payables/auto-add/{month}` - Batch add charges

**Dashboard:**
- `GET /api/dashboard/stats` - Get statistics
- `GET /api/dashboard/summary` - Get full summary

## 🛠️ Development

### Tech Stack Details

**Backend:**
- FastAPI (modern Python framework)
- SQLAlchemy (ORM)
- Pydantic (validation)
- Python-Jose (JWT)
- Passlib (password hashing)

**Frontend:**
- React (UI)
- React Router (navigation)
- Zustand (state management)
- Axios (HTTP)
- Tailwind CSS (styling)
- Vite (build tool)

### Add New Features

1. **Backend:** Add endpoint in `api/app/routes/`
2. **Frontend:** Create page in `web/src/pages/`
3. **Database:** Update models in `api/app/models/models.py`

See detailed guides in api/README.md and web/README.md.

## 🐛 Troubleshooting

### Backend Connection Error
```bash
# Start PostgreSQL
docker run --name hdm-postgres -e POSTGRES_PASSWORD=postgres -d -p 5432:5432 postgres:15

# Test connection
psql postgres://postgres:postgres@localhost:5432/hdm_tower
```

### Frontend Can't Connect to API
- Check backend is running on http://localhost:8000
- Check `VITE_API_URL` in `web/.env`
- Clear browser cache

### Database Reset
```bash
cd api
python3 init_db.py  # Recreates all tables and test data
```

## 📊 Database Schema

**users** - Admin users with roles
**units** - Property units (A1, B2, etc.)
**occupants** - Tenant information
**payables** - Monthly service charges

## 🎓 Learning Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [React Documentation](https://react.dev/)
- [PostgreSQL Documentation](https://www.postgresql.org/docs/)
- [Tailwind CSS](https://tailwindcss.com/)
- [Progressive Web Apps](https://web.dev/progressive-web-apps/)

## 📈 Future Enhancements

- Email notifications for pending charges
- Payment gateway integration
- Security camera integration
- Advanced analytics and reporting
- Maintenance request system
- Multi-property management

## 📄 License

Created for HDM Tower Management.

## 👨‍💻 Developer

Original System: Wasef
Modern Web Platform: AI-Assisted Development

## 💬 Support

1. Check [API Documentation](http://localhost:8000/docs)
2. Review backend README at `api/README.md`
3. Review frontend README at `web/README.md`
4. Check troubleshooting sections above

---

**Last Updated:** March 2024
**Version:** 2.0 (Web Platform)
