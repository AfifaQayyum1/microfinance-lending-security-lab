# Task 3 – Session Security Verification

## Changes
Updated `fixed_app.py` session cookie configuration:

- SESSION_COOKIE_HTTPONLY=True
- SESSION_COOKIE_SECURE=True
- SESSION_COOKIE_SAMESITE="Lax"

## Verification
Python Flask test client confirmed:

- HttpOnly: True
- Secure: True
- SameSite: Lax

## HTTPS Test
Local HTTPS server started on `127.0.0.1:5001` using a self-signed certificate.

The login endpoint returned HTTP 200 OK.

## Result
All three session cookie security flags were verified successfully.

Note: HTTPS testing used a local development certificate. No production system was accessed.
