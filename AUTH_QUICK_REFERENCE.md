# Authentication Endpoints - Quick Reference

## All Available Endpoints

| # | Method | Endpoint | Auth | Description |
|---|--------|----------|------|-------------|
| 1 | POST | `/api/auth/users/register/` | ❌ | Register new user |
| 2 | POST | `/api/auth/login/` | ❌ | Login & get tokens |
| 3 | POST | `/api/auth/token/` | ❌ | Login (legacy) & get tokens |
| 4 | POST | `/api/auth/token/refresh/` | ❌ | Refresh access token |
| 5 | POST | `/api/auth/forgot-password/` | ❌ | Request password reset token |
| 6 | POST | `/api/auth/reset-password/` | ❌ | Reset password with token |
| 7 | POST | `/api/auth/change-password/` | ✅ | Change password (logged in) |
| 8 | GET | `/api/auth/me/` | ✅ | Get current user profile |

**Auth:** ✅ = JWT token required | ❌ = No token required

---

## Required Fields by Endpoint

### 1. Register
```json
{
  "email": "string",
  "password": "string (min 8 chars)",
  "first_name": "string",
  "last_name": "string",
  "phone": "string (optional)",
  "user_type": "string (optional)"
}
```

### 2. Login / Token
```json
{
  "email": "string",
  "password": "string"
}
```

### 3. Refresh Token
```json
{
  "refresh": "string"
}
```

### 4. Forgot Password
```json
{
  "email": "string"
}
```

### 5. Reset Password
```json
{
  "token": "string (UUID)",
  "new_password": "string (min 8 chars)",
  "confirm_password": "string (must match)"
}
```

### 6. Change Password
```json
{
  "old_password": "string",
  "new_password": "string (min 8 chars)",
  "confirm_password": "string (must match)"
}
```

### 7. Me (No Body Required)
```
Just send GET request with Authorization header
```

---

## Common HTTP Headers

### For Authenticated Requests
```
Authorization: Bearer <ACCESS_TOKEN>
Content-Type: application/json
```

### For Public Requests
```
Content-Type: application/json
```

---

## Response Status Codes

| Code | Meaning |
|------|---------|
| 200 | OK - Success |
| 201 | Created - Resource created |
| 400 | Bad Request - Invalid input |
| 401 | Unauthorized - Invalid/missing token |
| 403 | Forbidden - Permission denied |
| 404 | Not Found |
| 500 | Server error |

---

## Quick Test Examples

### 1. Register
```bash
curl -X POST http://localhost:8000/api/auth/users/register/ \
  -H "Content-Type: application/json" \
  -d '{
    "email": "john@example.com",
    "password": "SecurePass123",
    "first_name": "John",
    "last_name": "Doe"
  }'
```

### 2. Login
```bash
curl -X POST http://localhost:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{
    "email": "john@example.com",
    "password": "SecurePass123"
  }'
```
**Response includes:**
- `access` - Use for API requests
- `refresh` - Use to get new access token
- `user` - User details

### 3. Use Access Token
```bash
curl -X GET http://localhost:8000/api/auth/me/ \
  -H "Authorization: Bearer <access_token_here>"
```

### 4. Refresh Access Token
```bash
curl -X POST http://localhost:8000/api/auth/token/refresh/ \
  -H "Content-Type: application/json" \
  -d '{"refresh": "<refresh_token_here>"}'
```

### 5. Request Password Reset
```bash
curl -X POST http://localhost:8000/api/auth/forgot-password/ \
  -H "Content-Type: application/json" \
  -d '{"email": "john@example.com"}'
```
**Response includes:**
- `message` - Confirmation message
- `token` - Reset token (in production, sent via email)

### 6. Reset Password
```bash
curl -X POST http://localhost:8000/api/auth/reset-password/ \
  -H "Content-Type: application/json" \
  -d '{
    "token": "<reset_token_from_forgot_password>",
    "new_password": "NewSecurePass123",
    "confirm_password": "NewSecurePass123"
  }'
```

### 7. Change Password (Logged In)
```bash
curl -X POST http://localhost:8000/api/auth/change-password/ \
  -H "Authorization: Bearer <access_token>" \
  -H "Content-Type: application/json" \
  -d '{
    "old_password": "SecurePass123",
    "new_password": "NewSecurePass123",
    "confirm_password": "NewSecurePass123"
  }'
```

---

## Token Flow Diagram

```
┌─────────────────┐
│   User          │
└────────┬────────┘
         │
         ├──────────────────────────────────────┐
         │                                      │
    1. Register/Login                    2. Forgot Password
    (POST users/register/)               (POST forgot-password/)
    (POST login/)                               │
         │                                      │
         ├──────────────────────────────────────┤
         │                                      │
    Returns:                            Returns:
    - access_token                      - reset_token
    - refresh_token
         │
         ├─────────────────────────────────────────┐
         │                                         │
    3. Use Access Token             4. Reset Password
    (GET me/)                       (POST reset-password/)
    (POST change-password/)                │
         │                                 │
         ├─────────────────────────────────┤
         │
    5. Token Expires
         │
    6. Refresh Token
    (POST token/refresh/)
         │
    Returns:
    - new_access_token
```

---

## Typical Authentication Flow for Frontend

```javascript
// 1. Register
POST /api/auth/users/register/
→ User account created

// 2. Login
POST /api/auth/login/
→ Get access_token and refresh_token
→ Store tokens locally

// 3. Make API requests with token
GET /api/auth/me/
Headers: Authorization: Bearer access_token

// 4. When token expires
POST /api/auth/token/refresh/
Body: { refresh: refresh_token }
→ Get new access_token
→ Update stored access_token

// 5. Change password
POST /api/auth/change-password/
Body: { old_password, new_password, confirm_password }
Headers: Authorization: Bearer access_token

// 6. Forgot password
POST /api/auth/forgot-password/
Body: { email }
→ Get reset_token (or receive via email)

// 7. Reset password
POST /api/auth/reset-password/
Body: { token, new_password, confirm_password }
→ Account password reset, login again
```

---

## Password Requirements

- **Minimum length:** 8 characters
- **Cannot be:** entirely numeric
- **Cannot be:** common passwords (123456, password, etc.)
- **Cannot contain:** too much user information
- **Examples of strong passwords:**
  - `MyP@ssw0rd!`
  - `SecurePass123`
  - `H0me$xY#2026`

---

## Error Handling Guide

### Registration Errors
```json
{
  "email": ["A user with that email already exists."],
  "password": ["This password is too common.", "This password is entirely numeric."]
}
```

### Login Errors
```json
{
  "detail": "Invalid email or password"
}
```

### Token Expiration
```json
{
  "detail": "Token is invalid or expired"
}
```

### Password Reset Errors
```json
{
  "token": ["Invalid or expired reset token."],
  "new_password": ["This password is too common."],
  "confirm_password": ["Passwords do not match."]
}
```

---

## Important Notes

1. **Token Storage:** Store tokens securely (HTTPOnly cookies or secure local storage)
2. **HTTPS:** Always use HTTPS in production
3. **Refresh Token:** Keep refresh_token secret, use access_token for API calls
4. **Token Lifetime:**
   - Access Token: 60 minutes
   - Refresh Token: 7 days
   - Reset Token: 24 hours
5. **Rate Limiting:** Consider implementing on login/password reset
6. **Email Verification:** Consider requiring email verification on registration

---

## Troubleshooting

| Issue | Solution |
|-------|----------|
| 401 Unauthorized | Token missing or expired. Send valid access token in Authorization header |
| 400 Bad Request | Check request body, missing required fields or invalid format |
| 404 Not Found | Wrong endpoint URL. Check spelling |
| 500 Server Error | Contact support or check server logs |

---

**For complete API documentation, see:** `API_AUTHENTICATION_DOCS.md`

