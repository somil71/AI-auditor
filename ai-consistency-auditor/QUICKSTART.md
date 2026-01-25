# AI Consistency Auditor - Quick Start Guide

## Prerequisites

Before running the application, make sure you have installed:

1. **Python 3.11+** - Download from https://www.python.org/
2. **Node.js 18+** - Download from https://nodejs.org/

## Quick Start (Easiest Method)

### Windows Users

Simply run the PowerShell script:

```powershell
cd ai-consistency-auditor
.\run.ps1
```

Select option **5** for full setup (installs dependencies and starts both services).

## Manual Setup

### Step 1: Install Backend Dependencies

```bash
cd backend
python -m venv venv
venv\Scripts\activate  # On Windows
pip install -r requirements.txt
```

### Step 2: Install Frontend Dependencies

```bash
cd ../frontend
npm install
```

### Step 3: Start Backend

```bash
cd backend
venv\Scripts\activate
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Backend will be available at:
- **API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs

### Step 4: Start Frontend (in new terminal)

```bash
cd frontend
npm run dev
```

Frontend will be available at: **http://localhost:5173**

## Testing the Application

### Option 1: Use Sample Data

1. Navigate to http://localhost:5173
2. Go to "Upload Data" page
3. Upload `backend/sample_data/employee_before.json`
4. Upload `backend/sample_data/employee_after.json`
5. Go to "Define Rules" and create:
   - `salary NON_DECREASING` (HIGH severity)
   - `department NON_NULL` (MEDIUM severity)
   - `hire_date IMMUTABLE` (HIGH severity)
6. Go to Dashboard
7. Select both uploaded files
8. Click "Run Audit"
9. View the violations detected!

### Option 2: Use Your Own Data

1. Create two JSON files with your data (before and after states)
2. Upload them through the UI
3. Define custom rules for your data fields
4. Run an audit and see the results

## Application Features

- **Data Upload**: Upload JSON files representing different data states
- **Rule Definition**: Create consistency rules (NON_DECREASING, IMMUTABLE, NON_NULL)
- **Audit Execution**: Compare data states and detect violations
- **Violation Detection**: Automatic classification by severity (HIGH/MEDIUM/LOW)
- **Explanations**: Human-readable explanations for each violation
- **Audit History**: View past audits and their results
- **Report Generation**: Generate comprehensive audit reports

## API Endpoints

### Data Management
- `POST /api/v1/data/upload` - Upload data file
- `GET /api/v1/data` - List all data states

### Rule Management
- `POST /api/v1/rules` - Create new rule
- `GET /api/v1/rules` - List all rules
- `PUT /api/v1/rules/{id}` - Update rule
- `DELETE /api/v1/rules/{id}` - Delete rule

### Audit Operations
- `POST /api/v1/audit` - Run audit between two data states
- `GET /api/v1/audit/{id}` - Get audit details
- `GET /api/v1/audit` - Get audit history

### Reports
- `GET /api/v1/reports/{audit_id}` - Generate audit report

## Troubleshooting

### Backend won't start
- Make sure Python 3.11+ is installed: `python --version`
- Check if virtual environment is activated
- Verify all dependencies are installed: `pip list`

### Frontend won't start
- Make sure Node.js is installed: `node --version`
- Check if node_modules exists: `npm install`
- Try clearing cache: `npm cache clean --force`

### MongoDB Connection Issues
- The application uses in-memory storage by default
- MongoDB is optional and will fall back gracefully
- To use MongoDB, install it and update MONGO_URL in backend/.env

### Port Already in Use
- Backend default: 8000
- Frontend default: 5173
- Change ports in the startup commands if needed

## Configuration

### Backend Configuration (backend/.env)
```
PROJECT_NAME=AI Consistency Auditor
SECRET_KEY=dev-secret-key-change-in-production
BACKEND_CORS_ORIGINS=["http://localhost:3000","http://localhost:5173"]
MONGO_URL=mongodb://localhost:27017
```

### Frontend Configuration (frontend/.env)
```
VITE_API_URL=http://localhost:8000/api/v1
```

## Docker Deployment (Alternative)

If you prefer Docker:

```bash
docker-compose up --build
```

Services will be available at:
- Frontend: http://localhost:80
- Backend: http://localhost:8000
- MongoDB: localhost:27017

## Support

For issues or questions:
1. Check the main README.md for detailed documentation
2. View API documentation at http://localhost:8000/docs
3. Review backend/sample_data/README.md for examples

## Next Steps

1. Explore the API documentation at http://localhost:8000/docs
2. Try the sample data to understand the workflow
3. Create your own data files and rules
4. Review the ARCHITECTURE.md for system design details
