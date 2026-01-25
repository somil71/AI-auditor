# Changelog

All notable changes to the AI Consistency Auditor project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- Structured logging throughout the application with file and console outputs
- File size validation (10MB limit) on data uploads
- File extension validation (.json only) on uploads
- Frontend API error handling with proper error messages
- Enhanced rule engine supporting STATUS_PASS, THRESHOLD_MAX, THRESHOLD_MIN rules
- Sample consistency data files for testing
- Comprehensive code review documentation
- Implementation guide for enhanced auditing features
- CHANGELOG.md for tracking changes

### Changed
- Switched from sequential integer IDs to UUIDs for audits and rules (prevents race conditions)
- Updated models to support both string (UUID) and integer IDs for backward compatibility
- Improved .gitignore with better organization and additional entries
- Replaced anchor tags with React Router Link components in Dashboard (prevents page reloads)
- Enhanced API service with proper error handling and response checking
- Improved error handling in audit route with detailed logging

### Fixed
- **CRITICAL**: Race condition in ID generation (concurrent requests could get same ID)
- **CRITICAL**: Missing file size validation (DoS vulnerability)
- **CRITICAL**: audit_id used before definition in audit.py
- Missing await for async save operation in data.py
- Generic exception handling that lost debugging context
- Frontend API calls silently failing on errors
- Route path duplication issue in audit history endpoint

### Security
- Added file size limit to prevent DoS attacks via large uploads
- Added JSON structure validation to prevent malformed data injection
- Improved error handling to prevent information leakage

## [1.0.0] - 2024-01-25

### Initial Release
- Backend API with FastAPI
- Frontend UI with React and Tailwind CSS
- MongoDB integration with in-memory fallback
- Diff engine for comparing data states
- Rule engine with NON_DECREASING, IMMUTABLE, NON_NULL rules
- Violation classification by severity
- Explanation service for human-readable violation descriptions
- Docker support with docker-compose
- Complete documentation (README, ARCHITECTURE, DEBUGGING_NOTES)
- Sample employee data for testing
