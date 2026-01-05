# Architecture Documentation

## Frontend-Backend Interaction

### API Communication Flow
1. Frontend makes HTTP requests to `/api/v1/*` endpoints
2. Backend validates requests using Pydantic models
3. Business logic executes in services (diff, rule evaluation)
4. Data persisted via repositories (MongoDB or in-memory)
5. Responses returned with consistent JSON schema

### State Flow
- **Upload**: File → Frontend → API → Repository → DataState stored
- **Rule Creation**: Form → API → Repository → Rule stored
- **Audit Execution**: Data IDs → API → Diff Engine → Rule Engine → Violations → AuditLog stored
- **History Retrieval**: Page load → API → Repository → Data displayed

### Key Design Decisions
- **Async/Await**: All database operations are async for scalability
- **Fallback Storage**: MongoDB preferred, in-memory fallback for development
- **Separation of Concerns**: Services handle logic, repositories handle data, routes handle HTTP
- **Error Handling**: Global exception handlers with consistent error responses
- **Validation**: Request validation at API layer prevents invalid data

## API Contracts

### Request/Response Schemas
- All POST/PUT requests expect JSON bodies validated by Pydantic
- Responses include `error` flag and consistent structure
- File uploads use multipart/form-data
- Error responses: `{ "detail": "message", "error": true }`

### Authentication
- Currently none; add JWT/OAuth for production
- CORS configured for frontend origins

## Data Models

### Core Entities
- **DataState**: Uploaded JSON data with metadata
- **Rule**: Consistency rule with conditions and severity
- **AuditLog**: Audit execution record with violation summary
- **Violation**: Detected inconsistency with explanation

### Relationships
- AuditLog references multiple Violations
- Violations reference Rules and DataStates
- Rules are global and applied to all audits

## Scalability Considerations
- Async database operations support high concurrency
- Diff engine processes data in memory for speed
- Rule engine evaluates all rules per audit (optimize with indexing if needed)
- Frontend uses efficient React patterns for large lists