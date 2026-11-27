# ProductHub — FastAPI & Vue.js Admin System

A full-stack product and inventory management system built with **FastAPI**, **PostgreSQL**, **JWT Authentication (bcrypt + PyJWT)**, **Image Uploads**, and a modern **Sidebar Admin Dashboard** built with **Vue.js 3**.

---

## Authentication & Login Flow

- **Login First Gate**: When opening the application, users are greeted with the **Sign In / Sign Up** page before accessing the dashboard.
- **Auto-Fill Admin Demo**: Includes a 1-click auto-fill helper card for the default administrator account:
  - **Email**: `panha.koeun142007@gmail.com`
  - **Password**: `password123`
  - **Role**: `admin`
- **Session Persistence**: Valid JWT tokens are securely stored in `localStorage` and automatically validated against PostgreSQL on startup via `/api/auth/me`.
- **Sign Out**: Clicking sign-out instantly clears the session and returns to the Login Page.

---

## Clean Project Structure

```
python-crud-api/
├── backend/                   # Python FastAPI Backend
│   ├── routers/
│   │   ├── auth.py            # Authentication routes (login, register, me)
│   │   ├── products.py        # Product CRUD routes (with image_url support)
│   │   ├── users.py           # Admin user management & role assignment
│   │   └── upload.py          # Image upload endpoint
│   ├── uploads/               # Product images storage (mounted statically at /uploads)
│   ├── database.py            # PostgreSQL connection & SessionLocal
│   ├── models.py              # SQLAlchemy models (User, Product)
│   ├── schemas.py             # Pydantic request & response schemas
│   ├── security.py            # Password hashing, JWT tokens, require_admin
│   ├── main.py                # FastAPI entry point & static frontend serving
│   ├── requirements.txt       # Backend dependencies
│   └── .env                   # Database and JWT secret settings
│
├── frontend/                  # Vue.js 3 Frontend (Vite)
│   ├── src/
│   │   ├── components/
│   │   │   ├── LoginPage.vue  # Full-screen Sign In / Sign Up landing page
│   │   │   ├── Sidebar.vue    # Collapsible sidebar navigation system
│   │   │   ├── AnalyticsView.vue # KPI overview & stock health analytics
│   │   │   ├── UsersView.vue  # User accounts management (Admin only)
│   │   │   ├── SettingsView.vue # PostgreSQL database & system settings
│   │   │   ├── ProductModal.vue # Product modal with file upload & presets
│   │   │   ├── DeleteModal.vue  # Safe delete confirmation dialog
│   │   │   └── Toast.vue      # Floating notification alerts
│   │   ├── App.vue            # Main application layout & auth gate
│   │   ├── api.js             # Axios client with JWT interceptor
│   │   └── style.css          # Design system styling
│   ├── dist/                  # Production build (automatically served by FastAPI)
│   └── package.json
│
├── app/                       # Compatibility shim for legacy scripts
└── README.md
```

---

## How to Run

### 1. Start the Backend
From the root directory:
```powershell
uvicorn backend.main:app --reload --port 8000
```
*(Or `cd backend; uvicorn main:app --reload --port 8000`)*

- **API Documentation (Swagger UI)**: [http://localhost:8000/docs](http://localhost:8000/docs)
- **Production Vue UI**: [http://localhost:8000/](http://localhost:8000/)

### 2. Start the Vue Frontend (Development Mode)
In another terminal:
```powershell
cd frontend
npm run dev
```
Open [http://localhost:5173/](http://localhost:5173/) in your browser.
