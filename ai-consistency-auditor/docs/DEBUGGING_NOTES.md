# Debugging Notes

## Issues Fixed

### 1. Route Path Duplication
**Root Cause**: API router prefixes combined with route paths caused duplicated segments (e.g., /data/data instead of /data).
**Fix**: Removed redundant path segments from route decorators. Changed @router.get("/data") to @router.get("/") with prefix="/data". Applied to all routers (data, rules, audit, reports).

### 2. Backend Import Errors
**Root Cause**: PYTHONPATH not set correctly when running uvicorn from outside backend directory.
**Fix**: Use backend's local venv. Run from backend directory: `.\venv\Scripts\activate ; python -m uvicorn app.main:app --host 0.0.0.0 --port 8000`

### 3. CORS Configuration
**Root Cause**: CORS origins didn't include frontend dev server port (5173).
**Fix**: Updated .env BACKEND_CORS_ORIGINS to include "http://localhost:5173".

### 4. Frontend API Calls Mismatch
**Root Cause**: Frontend called /audits but backend had /audit/audits due to prefix duplication.
**Fix**: Changed audit history route to /history and updated frontend to call /audit/history.

### 5. Virtual Environment Confusion
**Root Cause**: Multiple venvs (project root and backend) with inconsistent packages.
**Fix**: Use backend/venv exclusively for backend. Ensure packages installed in correct venv.

### 1. File Upload Stuck at "Uploading..."
**Root Cause**: Frontend loading state not resetting due to async API call hanging or error not handled.
**Fix**: Ensured `finally` block always sets `uploading = false`. Added proper error handling in `catch` block. Verified backend route `/api/v1/data/upload` accepts multipart/form-data.

### 2. Missing Post-Upload Flow
**Root Cause**: No guidance after successful upload; user didn't know next steps.
**Fix**: Added success message with "Go to Dashboard" link in UploadData component. Updated to use React Router Link for navigation.

### 3. History Not Displaying
**Root Cause**: Frontend not calling GET endpoints on page load; backend routes not returning data.
**Fix**: Added `useEffect` with `loadData/loadRules/loadAudits` in respective pages. Ensured backend async routes return correct data structures. Fixed repository methods to handle MongoDB and in-memory modes.

### 4. Rules Isolated
**Root Cause**: Rules created but not persisted or used in audits.
**Fix**: Implemented MongoDB repositories with async operations. Rules now saved and retrieved. Audit engine loads all rules automatically.

### 5. Audit Flow Incomplete
**Root Cause**: Audit execution not implemented; violations not generated or saved.
**Fix**: Completed audit route with diff computation, rule evaluation, violation classification, and explanation generation. Added violation saving with audit_id reference.

### 6. Backend Validation Issues
**Root Cause**: Silent failures in async routes; missing return statements; no error handling.
**Fix**: Added global exception handlers in main.py. Made all routes async. Ensured proper HTTP status codes and error responses.

### 7. Frontend Stability
**Root Cause**: Broken imports, missing data guards, non-functional buttons.
**Fix**: Verified all imports exist. Added loading states and empty state UI. Replaced `<a href>` with `<Link>` for routing.

### 8. UX/UI Completion
**Root Cause**: No feedback for actions; empty states not handled.
**Fix**: Added loading indicators, success/error messages. Implemented empty state messaging with actionable links.

### 9. Library/Config Issues
**Root Cause**: Hardcoded URLs, missing env vars, Tailwind not configured for dark mode.
**Fix**: Used `VITE_API_URL` env var. Ensured Tailwind dark mode enabled. Verified package.json dependencies.

## Common Debugging Steps

### Frontend Issues
1. Check browser console for API errors
2. Verify VITE_API_URL matches backend port
3. Ensure React Router paths match component expectations
4. Check Tailwind classes for dark mode consistency

### Backend Issues
1. Check uvicorn logs for startup errors
2. Verify MongoDB connection or fallback to in-memory
3. Test endpoints with curl/Postman
4. Check Pydantic validation errors

### Database Issues
1. If MongoDB fails, ensure in-memory fallback works
2. Check repository async methods return expected data
3. Verify data persistence across restarts

### Docker Issues
1. Ensure ports not conflicting
2. Check container logs with `docker logs`
3. Verify environment variables passed correctly

## Known Limitations
- Rules are simple field-based; complex logic needs extension
- Diff engine assumes shallow JSON structures
- No user authentication or authorization
- Frontend assumes single-user scenario

## Future Improvements
- Add real-time audit progress
- Implement user sessions and multi-tenancy
- Add export functionality for audit reports
- Optimize for large datasets with pagination