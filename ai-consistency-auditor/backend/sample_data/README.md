# Sample Data for AI Consistency Auditor

This directory contains sample JSON data files to test the AI Consistency Auditor application.

## Files

### employee_before.json
Represents the initial state of employee data with the following fields:
- `employee_id`: Unique identifier (should be immutable)
- `name`: Employee name
- `email`: Employee email address
- `department`: Department name (should be non-null)
- `salary`: Employee salary (should be non-decreasing)
- `hire_date`: Date of hire (should be immutable)
- `status`: Employment status
- `manager`: Manager name
- `projects`: List of assigned projects

### employee_after.json
Represents the employee data after some changes, containing violations:
1. **Salary decreased**: From 75000 to 65000 (violates NON_DECREASING rule)
2. **Department is empty**: Empty string instead of "Engineering" (violates NON_NULL rule)
3. **Hire date changed**: From "2022-01-15" to "2022-02-20" (violates IMMUTABLE rule)
4. **New field added**: "location" field added

## How to Use

1. **Start the Application**: 
   ```bash
   # Backend
   cd backend
   python -m venv venv
   venv\Scripts\activate
   pip install -r requirements.txt
   uvicorn app.main:app --reload

   # Frontend (in new terminal)
   cd frontend
   npm install
   npm run dev
   ```

2. **Upload Sample Data**:
   - Go to http://localhost:5173 (frontend)
   - Navigate to "Upload Data" page
   - Upload `employee_before.json` first
   - Upload `employee_after.json` second

3. **Define Rules**:
   - Go to "Define Rules" page
   - Create the following rules:
     - Rule 1: Name: `salary NON_DECREASING`, Severity: HIGH
     - Rule 2: Name: `department NON_NULL`, Severity: MEDIUM
     - Rule 3: Name: `hire_date IMMUTABLE`, Severity: HIGH

4. **Run Audit**:
   - Go to Dashboard
   - Select `employee_before.json` as "Old Data State"
   - Select `employee_after.json` as "New Data State"
   - Click "Run Audit"

5. **View Results**:
   - You should see 3 violations detected:
     - HIGH severity: Salary decreased
     - MEDIUM severity: Department is empty
     - HIGH severity: Hire date was modified

## Expected Violations

When you run an audit comparing these files with the appropriate rules, you should see:
- **1 HIGH severity violation**: Salary decreased from 75000 to 65000
- **1 MEDIUM severity violation**: Department became null/empty
- **1 HIGH severity violation**: Hire_date was modified (if IMMUTABLE rule is set)

## Customizing

Feel free to create your own JSON files to test different scenarios:
- Add more fields
- Test different data types
- Create complex nested structures
- Test various rule combinations
