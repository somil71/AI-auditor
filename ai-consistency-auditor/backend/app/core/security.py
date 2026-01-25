# FUTURE FEATURE: Security utilities for authentication and authorization
# Currently not implemented as the application doesn't have user authentication
#
# When implementing authentication, consider using:
# - python-jose for JWT tokens
# - passlib with bcrypt for password hashing
# - OAuth2 with Password Flow for API authentication
#
# This file is kept as a placeholder for future security features

from typing import Optional

def verify_token(token: str) -> bool:
    """Not implemented - placeholder for JWT token verification"""
    raise NotImplementedError(
        "Authentication not implemented. "
        "Use python-jose and implement JWT token validation when adding auth."
    )

def hash_password(password: str) -> str:
    """Not implemented - placeholder for password hashing"""
    raise NotImplementedError(
        "Authentication not implemented. "
        "Use passlib[bcrypt] for password hashing when adding user management."
    )

def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Not implemented - placeholder for password verification"""
    raise NotImplementedError(
        "Authentication not implemented. "
        "Use passlib[bcrypt] for password verification when adding auth."
    )
