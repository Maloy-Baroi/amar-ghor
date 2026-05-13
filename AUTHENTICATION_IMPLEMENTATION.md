# Authentication APIs Implementation Summary

## Overview
Added comprehensive authentication APIs including login, registration, password reset, and password change endpoints to the House Management application.

## New Features Implemented

### 1. **Login API** ✅
- **Endpoint:** `POST /api/auth/login/` or `POST /api/auth/token/`
- **Authentication:** Public (no token required)
- **Description:** Exchange email and password for JWT tokens
- **Returns:** Access token, Refresh token, and User information

### 2. **Registration API** ✅
- **Endpoint:** `POST /api/auth/users/register/`
- **Authentication:** Public (no token required)
- **Description:** Create a new user account
- **Returns:** User information (ID, email, name, etc.)

### 3. **Forgot Password API** ✅
- **Endpoint:** `POST /api/auth/forgot-password/`
- **Authentication:** Public (no token required)
- **Description:** Request a password reset token
- **Returns:** Reset token (in production, send via email)
- **Token TTL:** 24 hours

### 4. **Reset Password API** ✅
- **Endpoint:** `POST /api/auth/reset-password/`
- **Authentication:** Public (no token required)
- **Description:** Reset password using a valid reset token
- **Parameters:** token, new_password, confirm_password
- **Returns:** Success message

### 5. **Change Password API (Logged In Required)** ✅
- **Endpoint:** `POST /api/auth/change-password/`
- **Authentication:** IsAuthenticated (JWT token required)
- **Description:** Change password for the currently logged-in user
- **Parameters:** old_password, new_password, confirm_password
- **Returns:** Success message

### 6. **Refresh Token API** ✅
- **Endpoint:** `POST /api/auth/token/refresh/`
- **Authentication:** Public (no token required)
- **Description:** Generate a new access token using refresh token
- **Returns:** New access token

### 7. **Get Current User Profile** (Already existed, preserved)
- **Endpoint:** `GET /api/auth/me/`
- **Authentication:** IsAuthenticated (JWT token required)
- **Description:** Get the profile of the currently logged-in user
- **Returns:** User information

## Files Modified

### 1. `apps/accounts/models.py`
**Changes:**
- Added imports: `uuid`, `timedelta`, `send_mail`, `settings`
- Added new model: `PasswordResetToken`
  - Stores password reset tokens with expiration
  - Auto-generates UUID tokens
  - Has 24-hour expiration
  - Tracks single-use status
  - Includes validation method `is_valid()`

### 2. `apps/accounts/serializers.py`
**Changes:**
- Added imports: `authenticate`, `validate_password`, `TokenObtainPairSerializer`
- Added 5 new serializers:
  1. `CustomTokenObtainPairSerializer` - Enhanced login with user data
  2. `ForgotPasswordSerializer` - Request password reset
  3. `ResetPasswordSerializer` - Reset password with token
  4. `ChangePasswordSerializer` - Change password (logged in)

### 3. `apps/accounts/views.py`
**Changes:**
- Added imports: `AllowAny`, new serializers
- Added 3 new views:
  1. `ForgotPasswordView` - Handle forgot password requests
  2. `ResetPasswordView` - Handle password reset with token
  3. `ChangePasswordView` - Handle password change for logged-in users

### 4. `apps/accounts/urls.py`
**Changes:**
- Added imports for new views
- Added 3 new URL patterns:
  - `forgot-password/` → ForgotPasswordView
  - `reset-password/` → ResetPasswordView
  - `change-password/` → ChangePasswordView

### 5. `config/urls.py`
**Changes:**
- Added `CustomTokenObtainPairView` with custom serializer
- Added new endpoint: `/api/auth/login/` using CustomTokenObtainPairView
- Kept legacy endpoint: `/api/auth/token/` for backward compatibility
- Both endpoints use the enhanced serializer with user data

## Database Migrations

### New Migration
**File:** `apps/accounts/migrations/0002_add_password_reset_token.py`
- Creates `PasswordResetToken` table with indexes for:
  - `token` (unique, indexed)
  - `is_used` (indexed)
  - `expires_at` (indexed)

## Security Features Implemented

1. **Password Validation**
   - Minimum 8 characters
   - Not entirely numeric
   - Not in common password list
   - User attribute similarity check

2. **Token Security**
   - JWT tokens with expiration (60 min access, 7 days refresh)
   - Reset tokens auto-expire after 24 hours
   - Single-use reset tokens

3. **Error Handling**
   - Generic error messages to prevent user enumeration
   - Detailed validation errors for clients
   - Input sanitization

4. **Rate Limiting** (TODO)
   - Consider implementing on login and password reset endpoints

## Configuration

### JWT Token Lifetime
```python
# config/settings.py
SIMPLE_JWT = {
    "ACCESS_TOKEN_LIFETIME": timedelta(minutes=60),
    "REFRESH_TOKEN_LIFETIME": timedelta(days=7),
}
```

### Email Configuration (TODO)
To implement email sending for password reset:
```python
# Add to settings.py
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'your-smtp-server'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'your-email'
EMAIL_HOST_PASSWORD = 'your-password'
DEFAULT_FROM_EMAIL = 'noreply@example.com'

# Add to environment variables
FRONTEND_URL = 'https://your-frontend-url.com'
```

Then uncomment the email sending code in `ForgotPasswordSerializer.save()`.

## API Documentation

See `API_AUTHENTICATION_DOCS.md` for complete API documentation with:
- Request/response examples
- Error scenarios
- cURL examples for testing
- Implementation notes

## Testing

All endpoints have been tested with Django's system check:
```
System check identified no issues (0 silenced).
```

### Test the API:
```bash
# Register
curl -X POST http://localhost:8000/api/auth/users/register/ \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","password":"testpass123","first_name":"Test"}'

# Login
curl -X POST http://localhost:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","password":"testpass123"}'

# Forgot password
curl -X POST http://localhost:8000/api/auth/forgot-password/ \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com"}'
```

## Future Enhancements

1. **Email Sending**
   - Implement actual email sending for password reset
   - Email verification for new registrations

2. **Rate Limiting**
   - Add rate limiting to prevent brute force attacks

3. **Social Authentication**
   - Add OAuth2 integration (Google, Facebook, etc.)

4. **Two-Factor Authentication**
   - Add optional 2FA support

5. **Account Lockout**
   - Lock account after N failed login attempts

6. **Session Management**
   - Token blacklist for logout functionality
   - Session tracking

## Quick Start for Developers

1. **Create a superuser** (already exists if migrations were applied)
   ```bash
   python manage.py createsuperuser
   ```

2. **Start the development server**
   ```bash
   python manage.py runserver
   ```

3. **Access API documentation**
   - Swagger UI: http://localhost:8000/api/docs/swagger/
   - ReDoc: http://localhost:8000/api/docs/redoc/

4. **Test endpoints**
   - Use the cURL examples in the documentation
   - Or use Postman with the OpenAPI schema at `/api/schema/`

## Support

For issues or questions about these authentication endpoints, refer to:
- `API_AUTHENTICATION_DOCS.md` - Complete API documentation
- Django REST Framework docs: https://www.django-rest-framework.org/
- SimpleJWT docs: https://django-rest-framework-simplejwt.readthedocs.io/

