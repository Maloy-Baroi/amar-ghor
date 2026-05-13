# Authentication API Documentation

This document describes all the authentication endpoints available in the House Management API.

## Base URL
```
http://localhost:8000/api/auth/
```

## Endpoints

### 1. Registration
Create a new user account.

**Endpoint:** `POST /api/auth/users/register/`

**Permission:** Public (AllowAny)

**Request Body:**
```json
{
  "email": "user@example.com",
  "password": "securepassword123",
  "first_name": "John",
  "last_name": "Doe",
  "phone": "+8801234567890",
  "user_type": "owner"
}
```

**Response (201 Created):**
```json
{
  "id": 1,
  "email": "user@example.com",
  "first_name": "John",
  "last_name": "Doe",
  "phone": "+8801234567890",
  "user_type": "owner",
  "is_active": true,
  "is_staff": false,
  "created_at": "2026-05-13T12:00:00Z",
  "updated_at": "2026-05-13T12:00:00Z"
}
```

**Error Response (400 Bad Request):**
```json
{
  "email": ["This field may not be blank."],
  "password": ["This field may not be blank."]
}
```

---

### 2. Login
Obtain JWT access and refresh tokens.

**Endpoint:** `POST /api/auth/login/`

**Alternative Endpoint:** `POST /api/auth/token/`

**Permission:** Public (AllowAny)

**Request Body:**
```json
{
  "email": "user@example.com",
  "password": "securepassword123"
}
```

**Response (200 OK):**
```json
{
  "refresh": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "access": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "user": {
    "id": 1,
    "email": "user@example.com",
    "first_name": "John",
    "last_name": "Doe",
    "phone": "+8801234567890",
    "is_active": true,
    "is_staff": false
  }
}
```

**Error Response (400 Bad Request):**
```json
{
  "detail": "Invalid email or password"
}
```

---

### 3. Refresh Access Token
Generate a new access token using a refresh token.

**Endpoint:** `POST /api/auth/token/refresh/`

**Permission:** Public (AllowAny)

**Request Body:**
```json
{
  "refresh": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
}
```

**Response (200 OK):**
```json
{
  "access": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
}
```

**Error Response (401 Unauthorized):**
```json
{
  "detail": "Token is invalid or expired"
}
```

---

### 4. Forgot Password
Request a password reset token.

**Endpoint:** `POST /api/auth/forgot-password/`

**Permission:** Public (AllowAny)

**Request Body:**
```json
{
  "email": "user@example.com"
}
```

**Response (200 OK):**
```json
{
  "message": "Password reset token has been sent to your email.",
  "token": "550e8400-e29b-41d4-a716-446655440000"
}
```

**Note:** In production, the token should only be sent via email and not in the API response.

**Error Response (400 Bad Request):**
```json
{
  "email": ["No user found with this email address."]
}
```

---

### 5. Reset Password
Reset password using a valid reset token.

**Endpoint:** `POST /api/auth/reset-password/`

**Permission:** Public (AllowAny)

**Request Body:**
```json
{
  "token": "550e8400-e29b-41d4-a716-446655440000",
  "new_password": "newpassword123",
  "confirm_password": "newpassword123"
}
```

**Response (200 OK):**
```json
{
  "message": "Password has been reset successfully."
}
```

**Error Responses (400 Bad Request):**

Token is invalid or expired:
```json
{
  "token": ["Invalid or expired reset token."]
}
```

Passwords don't match:
```json
{
  "confirm_password": ["Passwords do not match."]
}
```

Invalid password (too weak):
```json
{
  "new_password": [
    "This password is too common.",
    "This password is entirely numeric."
  ]
}
```

---

### 6. Change Password (Logged In Required)
Change password for the currently logged-in user.

**Endpoint:** `POST /api/auth/change-password/`

**Permission:** IsAuthenticated (requires valid JWT token in Authorization header)

**Headers:**
```
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
```

**Request Body:**
```json
{
  "old_password": "currentpassword123",
  "new_password": "newpassword123",
  "confirm_password": "newpassword123"
}
```

**Response (200 OK):**
```json
{
  "message": "Password has been changed successfully."
}
```

**Error Responses (400 Bad Request):**

Wrong current password:
```json
{
  "old_password": ["Current password is incorrect."]
}
```

Passwords don't match:
```json
{
  "confirm_password": ["Passwords do not match."]
}
```

New password is same as old:
```json
{
  "new_password": ["New password must be different from the old password."]
}
```

---

### 7. Get Current User Profile
Get the profile information of the currently logged-in user.

**Endpoint:** `GET /api/auth/me/`

**Permission:** IsAuthenticated (requires valid JWT token in Authorization header)

**Headers:**
```
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
```

**Response (200 OK):**
```json
{
  "id": 1,
  "email": "user@example.com",
  "first_name": "John",
  "last_name": "Doe",
  "phone": "+8801234567890",
  "user_type": "owner",
  "is_active": true,
  "is_staff": false,
  "created_at": "2026-05-13T12:00:00Z",
  "updated_at": "2026-05-13T12:00:00Z"
}
```

---

## Password Reset Token Details

- **Token Lifetime:** 24 hours from creation
- **Token Format:** UUID4
- **Single Use:** Each token can only be used once
- **Validation:** Token is automatically marked as used after successful password reset

## Security Considerations

1. **HTTPS Only:** In production, all authentication endpoints should be accessed over HTTPS
2. **Password Requirements:** Minimum 8 characters, not entirely numeric, not in common password list
3. **Rate Limiting:** Consider implementing rate limiting on login and password reset endpoints
4. **Email Verification:** Consider implementing email verification after registration
5. **Token Expiration:** 
   - Access Token: 60 minutes (configurable via JWT_ACCESS_LIFETIME_MINUTES)
   - Refresh Token: 7 days (configurable via JWT_REFRESH_LIFETIME_DAYS)
   - Reset Token: 24 hours (hardcoded in PasswordResetToken model)

## Implementation Notes

### Environment Variables (for configuration)
```
JWT_ACCESS_LIFETIME_MINUTES=60
JWT_REFRESH_LIFETIME_DAYS=7
```

### Email Configuration (TODO)
The forget password endpoint currently returns the token in the response. In production, implement email sending:

```python
# In ForgotPasswordSerializer.save()
reset_url = f"{settings.FRONTEND_URL}/reset-password/?token={reset_token.token}"
send_mail(
    subject="Password Reset Request",
    message=f"Click this link to reset your password: {reset_url}",
    from_email=settings.DEFAULT_FROM_EMAIL,
    recipient_list=[email],
)
```

## Testing the APIs

### 1. Register a new user
```bash
curl -X POST http://localhost:8000/api/auth/users/register/ \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "password": "testpass123",
    "first_name": "Test",
    "last_name": "User"
  }'
```

### 2. Login
```bash
curl -X POST http://localhost:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "password": "testpass123"
  }'
```

### 3. Request password reset
```bash
curl -X POST http://localhost:8000/api/auth/forgot-password/ \
  -H "Content-Type: application/json" \
  -d '{"email": "test@example.com"}'
```

### 4. Reset password
```bash
curl -X POST http://localhost:8000/api/auth/reset-password/ \
  -H "Content-Type: application/json" \
  -d '{
    "token": "550e8400-e29b-41d4-a716-446655440000",
    "new_password": "newpass123",
    "confirm_password": "newpass123"
  }'
```

### 5. Change password (logged in)
```bash
curl -X POST http://localhost:8000/api/auth/change-password/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -d '{
    "old_password": "testpass123",
    "new_password": "newpass123",
    "confirm_password": "newpass123"
  }'
```

### 6. Get current user
```bash
curl -X GET http://localhost:8000/api/auth/me/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

### 7. Refresh access token
```bash
curl -X POST http://localhost:8000/api/auth/token/refresh/ \
  -H "Content-Type: application/json" \
  -d '{"refresh": "YOUR_REFRESH_TOKEN"}'
```

