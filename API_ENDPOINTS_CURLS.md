# House Management System - Complete API Endpoints & CURL Commands

## Table of Contents
1. [Authentication](#authentication)
2. [Accounts Management](#accounts-management)
3. [Properties Management](#properties-management)
4. [Ownership Management](#ownership-management)
5. [Tenancy Management](#tenancy-management)
6. [Households Management](#households-management)
7. [Permissions Management](#permissions-management)
8. [Rents Management](#rents-management)
9. [Bills Management](#bills-management)
10. [Food Management](#food-management)
11. [Payments Management](#payments-management)
12. [Decisions Management](#decisions-management)
13. [Services Management](#services-management)
14. [Audit Management](#audit-management)
15. [Notifications Management](#notifications-management)

---

## Base Configuration

**Base URL:** `http://localhost:8000/api/` (or your deployed domain)

**Authentication:** JWT Bearer Token

**Headers for authenticated requests:**
```
Content-Type: application/json
Authorization: Bearer {access_token}
```

---

## Authentication

### 1. Login / Obtain JWT Token
Authenticate a user and receive access and refresh tokens.

```bash
curl -X POST "http://localhost:8000/api/auth/login/" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "password": "your_password"
  }'
```

**Alternative endpoint:**
```bash
curl -X POST "http://localhost:8000/api/auth/token/" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "password": "your_password"
  }'
```

**Response:**
```json
{
  "access": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "refresh": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "user_id": 1,
  "email": "user@example.com"
}
```

---

### 2. Refresh Access Token
Obtain a new access token using the refresh token.

```bash
curl -X POST "http://localhost:8000/api/auth/token/refresh/" \
  -H "Content-Type: application/json" \
  -d '{
    "refresh": "your_refresh_token"
  }'
```

---

## Accounts Management

### Users

#### 1. List All Users
Get a paginated list of all users with optional filtering.

```bash
curl -X GET "http://localhost:8000/api/auth/users/" \
  -H "Authorization: Bearer {access_token}"
```

**With filters and pagination:**
```bash
curl -X GET "http://localhost:8000/api/auth/users/?page=1&page_size=10&search=john&user_type=owner" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 2. Create a New User
Register a new user account.

```bash
curl -X POST "http://localhost:8000/api/auth/users/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {access_token}" \
  -d '{
    "email": "newuser@example.com",
    "password": "SecurePassword123!",
    "first_name": "John",
    "last_name": "Doe",
    "phone": "+8801700000000",
    "user_type": "owner"
  }'
```

---

#### 3. Retrieve User Details
Get details of a specific user.

```bash
curl -X GET "http://localhost:8000/api/auth/users/{user_id}/" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 4. Update User Information
Update user profile information.

```bash
curl -X PATCH "http://localhost:8000/api/auth/users/{user_id}/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {access_token}" \
  -d '{
    "first_name": "Jane",
    "last_name": "Smith",
    "phone": "+8801700000001"
  }'
```

---

#### 5. Delete User (Soft Delete)
Soft delete a user account.

```bash
curl -X DELETE "http://localhost:8000/api/auth/users/{user_id}/" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 6. Get Current User (Me)
Get the profile information of the authenticated user.

```bash
curl -X GET "http://localhost:8000/api/auth/me/" \
  -H "Authorization: Bearer {access_token}"
```

---

### User Profiles

#### 1. List All User Profiles
Get all user profiles.

```bash
curl -X GET "http://localhost:8000/api/auth/profiles/" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 2. Create User Profile
Create a profile for a user.

```bash
curl -X POST "http://localhost:8000/api/auth/profiles/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {access_token}" \
  -d '{
    "user": 1,
    "date_of_birth": "1990-05-15",
    "gender": "male",
    "nid_number": "1234567890123",
    "passport_number": "AB123456",
    "occupation": "Software Engineer",
    "emergency_contact_name": "Jane Doe",
    "emergency_contact_phone": "+8801700000002",
    "verification_status": "unverified"
  }'
```

---

#### 3. Retrieve User Profile
Get details of a specific user profile.

```bash
curl -X GET "http://localhost:8000/api/auth/profiles/{profile_id}/" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 4. Update User Profile
Update user profile information.

```bash
curl -X PATCH "http://localhost:8000/api/auth/profiles/{profile_id}/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {access_token}" \
  -d '{
    "occupation": "Senior Software Engineer",
    "gender": "female",
    "verification_status": "verified"
  }'
```

---

#### 5. Delete User Profile
Delete a user profile.

```bash
curl -X DELETE "http://localhost:8000/api/auth/profiles/{profile_id}/" \
  -H "Authorization: Bearer {access_token}"
```

---

### Addresses

#### 1. List All Addresses
Get addresses with filtering options.

```bash
curl -X GET "http://localhost:8000/api/auth/addresses/" \
  -H "Authorization: Bearer {access_token}"
```

**With filters:**
```bash
curl -X GET "http://localhost:8000/api/auth/addresses/?address_type=present&city=Dhaka" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 2. Create an Address
Add a new address for a user.

```bash
curl -X POST "http://localhost:8000/api/auth/addresses/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {access_token}" \
  -d '{
    "user": 1,
    "address_type": "present",
    "line_1": "123 Main Street",
    "line_2": "Apartment 4B",
    "city": "Dhaka",
    "district": "Dhaka",
    "division": "Dhaka",
    "postal_code": "1200",
    "country": "Bangladesh",
    "latitude": 23.8103,
    "longitude": 90.4125,
    "is_primary": true
  }'
```

---

#### 3. Retrieve an Address
Get details of a specific address.

```bash
curl -X GET "http://localhost:8000/api/auth/addresses/{address_id}/" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 4. Update an Address
Modify an existing address.

```bash
curl -X PATCH "http://localhost:8000/api/auth/addresses/{address_id}/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {access_token}" \
  -d '{
    "city": "Chittagong",
    "district": "Chittagong",
    "postal_code": "4000"
  }'
```

---

#### 5. Delete an Address
Remove an address.

```bash
curl -X DELETE "http://localhost:8000/api/auth/addresses/{address_id}/" \
  -H "Authorization: Bearer {access_token}"
```

---

### Password Management

#### 1. Change Password
Change password for the authenticated user.

```bash
curl -X POST "http://localhost:8000/api/auth/change-password/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {access_token}" \
  -d '{
    "old_password": "CurrentPassword123!",
    "new_password": "NewPassword456!"
  }'
```

---

#### 2. Request Password Reset
Send a password reset link to user's email.

```bash
curl -X POST "http://localhost:8000/api/auth/forgot-password/" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com"
  }'
```

---

#### 3. Reset Password
Reset password using a reset token.

```bash
curl -X POST "http://localhost:8000/api/auth/reset-password/" \
  -H "Content-Type: application/json" \
  -d '{
    "token": "reset_token_from_email",
    "new_password": "NewPassword789!"
  }'
```

---

## Properties Management

### Plots

#### 1. List All Plots
Get all property plots.

```bash
curl -X GET "http://localhost:8000/api/properties/plots/" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 2. Create a Plot
Add a new plot.

```bash
curl -X POST "http://localhost:8000/api/properties/plots/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {access_token}" \
  -d '{
    "name": "Prime Land Plot A",
    "code": "PLOT-001",
    "address": 1,
    "area_size": 5000.00,
    "status": "active",
    "description": "A prime residential plot in the city center"
  }'
```

---

#### 3. Retrieve a Plot
Get details of a specific plot.

```bash
curl -X GET "http://localhost:8000/api/properties/plots/{plot_id}/" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 4. Update a Plot
Modify plot information.

```bash
curl -X PATCH "http://localhost:8000/api/properties/plots/{plot_id}/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {access_token}" \
  -d '{
    "area_size": 5500.00,
    "status": "active"
  }'
```

---

#### 5. Delete a Plot
Remove a plot.

```bash
curl -X DELETE "http://localhost:8000/api/properties/plots/{plot_id}/" \
  -H "Authorization: Bearer {access_token}"
```

---

### Buildings

#### 1. List All Buildings
Get all buildings.

```bash
curl -X GET "http://localhost:8000/api/properties/buildings/" \
  -H "Authorization: Bearer {access_token}"
```

**Filter by plot:**
```bash
curl -X GET "http://localhost:8000/api/properties/buildings/?plot=1" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 2. Create a Building
Add a new building.

```bash
curl -X POST "http://localhost:8000/api/properties/buildings/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {access_token}" \
  -d '{
    "plot": 1,
    "name": "Residential Tower A",
    "code": "BLDG-A",
    "total_floors": 15,
    "status": "active",
    "construction_year": 2020,
    "description": "Modern residential building with all modern amenities"
  }'
```

---

#### 3. Retrieve a Building
Get details of a specific building.

```bash
curl -X GET "http://localhost:8000/api/properties/buildings/{building_id}/" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 4. Update a Building
Modify building information.

```bash
curl -X PATCH "http://localhost:8000/api/properties/buildings/{building_id}/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {access_token}" \
  -d '{
    "total_floors": 16,
    "description": "Updated building description"
  }'
```

---

#### 5. Delete a Building
Remove a building.

```bash
curl -X DELETE "http://localhost:8000/api/properties/buildings/{building_id}/" \
  -H "Authorization: Bearer {access_token}"
```

---

### Floors

#### 1. List All Floors
Get all floors in buildings.

```bash
curl -X GET "http://localhost:8000/api/properties/floors/" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 2. Create a Floor
Add a new floor to a building.

```bash
curl -X POST "http://localhost:8000/api/properties/floors/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {access_token}" \
  -d '{
    "building": 1,
    "floor_number": 5,
    "label": "Fifth Floor"
  }'
```

---

#### 3. Retrieve a Floor
Get details of a specific floor.

```bash
curl -X GET "http://localhost:8000/api/properties/floors/{floor_id}/" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 4. Update a Floor
Modify floor information.

```bash
curl -X PATCH "http://localhost:8000/api/properties/floors/{floor_id}/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {access_token}" \
  -d '{
    "label": "Fifth Floor - Updated"
  }'
```

---

#### 5. Delete a Floor
Remove a floor.

```bash
curl -X DELETE "http://localhost:8000/api/properties/floors/{floor_id}/" \
  -H "Authorization: Bearer {access_token}"
```

---

### Flats

#### 1. List All Flats
Get all flats.

```bash
curl -X GET "http://localhost:8000/api/properties/flats/" \
  -H "Authorization: Bearer {access_token}"
```

**Filter by status:**
```bash
curl -X GET "http://localhost:8000/api/properties/flats/?status=vacant" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 2. Create a Flat
Add a new flat.

```bash
curl -X POST "http://localhost:8000/api/properties/flats/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {access_token}" \
  -d '{
    "floor": 1,
    "flat_number": "501",
    "label": "Flat 5-01",
    "size_sqft": 1200.00,
    "bedroom_count": 3,
    "bathroom_count": 2,
    "status": "vacant"
  }'
```

---

#### 3. Retrieve a Flat
Get details of a specific flat.

```bash
curl -X GET "http://localhost:8000/api/properties/flats/{flat_id}/" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 4. Update a Flat
Modify flat information.

```bash
curl -X PATCH "http://localhost:8000/api/properties/flats/{flat_id}/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {access_token}" \
  -d '{
    "status": "occupied",
    "bedroom_count": 4
  }'
```

---

#### 5. Delete a Flat
Remove a flat.

```bash
curl -X DELETE "http://localhost:8000/api/properties/flats/{flat_id}/" \
  -H "Authorization: Bearer {access_token}"
```

---

### Rooms

#### 1. List All Rooms
Get all rooms in flats.

```bash
curl -X GET "http://localhost:8000/api/properties/rooms/" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 2. Create a Room
Add a new room to a flat.

```bash
curl -X POST "http://localhost:8000/api/properties/rooms/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {access_token}" \
  -d '{
    "flat": 1,
    "room_number": "501-A",
    "room_type": "bedroom",
    "size_sqft": 300.00,
    "capacity": 2
  }'
```

---

#### 3. Retrieve a Room
Get details of a specific room.

```bash
curl -X GET "http://localhost:8000/api/properties/rooms/{room_id}/" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 4. Update a Room
Modify room information.

```bash
curl -X PATCH "http://localhost:8000/api/properties/rooms/{room_id}/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {access_token}" \
  -d '{
    "capacity": 3,
    "size_sqft": 320.00
  }'
```

---

#### 5. Delete a Room
Remove a room.

```bash
curl -X DELETE "http://localhost:8000/api/properties/rooms/{room_id}/" \
  -H "Authorization: Bearer {access_token}"
```

---

### Property Movements

#### 1. List All Property Movements
Get all user property movements (move in/out records).

```bash
curl -X GET "http://localhost:8000/api/properties/property-movements/" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 2. Create a Property Movement
Record a user movement (moving in or out).

```bash
curl -X POST "http://localhost:8000/api/properties/property-movements/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {access_token}" \
  -d '{
    "user": 1,
    "from_flat": 1,
    "to_flat": 2,
    "moved_at": "2024-01-15T10:30:00Z",
    "note": "User moved from flat A to flat B"
  }'
```

---

#### 3. Retrieve a Property Movement
Get details of a specific movement.

```bash
curl -X GET "http://localhost:8000/api/properties/property-movements/{movement_id}/" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 4. Update a Property Movement
Modify movement details.

```bash
curl -X PATCH "http://localhost:8000/api/properties/property-movements/{movement_id}/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {access_token}" \
  -d '{
    "note": "Updated movement note"
  }'
```

---

#### 5. Delete a Property Movement
Remove a movement record.

```bash
curl -X DELETE "http://localhost:8000/api/properties/property-movements/{movement_id}/" \
  -H "Authorization: Bearer {access_token}"
```

---

## Ownership Management

### Ownerships

#### 1. List All Ownerships
Get all property ownerships.

```bash
curl -X GET "http://localhost:8000/api/ownership/ownerships/" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 2. Create an Ownership
Register a property ownership.

```bash
curl -X POST "http://localhost:8000/api/ownership/ownerships/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {access_token}" \
  -d '{
    "owner": 1,
    "flat": 1,
    "ownership_percentage": 100.00,
    "start_date": "2020-01-01",
    "end_date": null,
    "status": "active"
  }'
```

---

#### 3. Retrieve an Ownership
Get details of a specific ownership.

```bash
curl -X GET "http://localhost:8000/api/ownership/ownerships/{ownership_id}/" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 4. Update an Ownership
Modify ownership details.

```bash
curl -X PATCH "http://localhost:8000/api/ownership/ownerships/{ownership_id}/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {access_token}" \
  -d '{
    "ownership_percentage": 50.00
  }'
```

---

#### 5. Delete an Ownership
Remove an ownership record.

```bash
curl -X DELETE "http://localhost:8000/api/ownership/ownerships/{ownership_id}/" \
  -H "Authorization: Bearer {access_token}"
```

---

### Ownership Transfers

#### 1. List All Ownership Transfers
Get all ownership transfer records.

```bash
curl -X GET "http://localhost:8000/api/ownership/ownership-transfers/" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 2. Create an Ownership Transfer
Record a transfer of property ownership.

```bash
curl -X POST "http://localhost:8000/api/ownership/ownership-transfers/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {access_token}" \
  -d '{
    "from_owner": 1,
    "to_owner": 2,
    "flat": 1,
    "transfer_date": "2024-01-10",
    "ownership_percentage": 100.00,
    "transfer_type": "sale",
    "notes": "Property sold to new owner"
  }'
```

---

#### 3. Retrieve an Ownership Transfer
Get details of a specific transfer.

```bash
curl -X GET "http://localhost:8000/api/ownership/ownership-transfers/{transfer_id}/" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 4. Update an Ownership Transfer
Modify transfer details.

```bash
curl -X PATCH "http://localhost:8000/api/ownership/ownership-transfers/{transfer_id}/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {access_token}" \
  -d '{
    "notes": "Updated transfer notes"
  }'
```

---

#### 5. Delete an Ownership Transfer
Remove a transfer record.

```bash
curl -X DELETE "http://localhost:8000/api/ownership/ownership-transfers/{transfer_id}/" \
  -H "Authorization: Bearer {access_token}"
```

---

## Tenancy Management

### Rental Agreements

#### 1. List All Rental Agreements
Get all rental agreements.

```bash
curl -X GET "http://localhost:8000/api/tenancy/rental-agreements/" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 2. Create a Rental Agreement
Add a new rental agreement.

```bash
curl -X POST "http://localhost:8000/api/tenancy/rental-agreements/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {access_token}" \
  -d '{
    "flat": 1,
    "landlord": 1,
    "start_date": "2024-01-01",
    "end_date": "2025-12-31",
    "monthly_rent": 15000.00,
    "security_deposit": 30000.00,
    "status": "active",
    "terms": "Standard residential rental agreement terms"
  }'
```

---

#### 3. Retrieve a Rental Agreement
Get details of a specific agreement.

```bash
curl -X GET "http://localhost:8000/api/tenancy/rental-agreements/{agreement_id}/" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 4. Update a Rental Agreement
Modify agreement details.

```bash
curl -X PATCH "http://localhost:8000/api/tenancy/rental-agreements/{agreement_id}/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {access_token}" \
  -d '{
    "monthly_rent": 16000.00,
    "status": "active"
  }'
```

---

#### 5. Delete a Rental Agreement
Remove an agreement.

```bash
curl -X DELETE "http://localhost:8000/api/tenancy/rental-agreements/{agreement_id}/" \
  -H "Authorization: Bearer {access_token}"
```

---

### Agreement Tenants

#### 1. List All Agreement Tenants
Get all tenants in agreements.

```bash
curl -X GET "http://localhost:8000/api/tenancy/agreement-tenants/" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 2. Add a Tenant to an Agreement
Register a tenant under a rental agreement.

```bash
curl -X POST "http://localhost:8000/api/tenancy/agreement-tenants/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {access_token}" \
  -d '{
    "rental_agreement": 1,
    "tenant": 2,
    "is_primary": true
  }'
```

---

#### 3. Retrieve an Agreement Tenant
Get details of a tenant in an agreement.

```bash
curl -X GET "http://localhost:8000/api/tenancy/agreement-tenants/{tenant_id}/" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 4. Update an Agreement Tenant
Modify tenant details.

```bash
curl -X PATCH "http://localhost:8000/api/tenancy/agreement-tenants/{tenant_id}/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {access_token}" \
  -d '{
    "is_primary": false
  }'
```

---

#### 5. Delete an Agreement Tenant
Remove a tenant from an agreement.

```bash
curl -X DELETE "http://localhost:8000/api/tenancy/agreement-tenants/{tenant_id}/" \
  -H "Authorization: Bearer {access_token}"
```

---

## Households Management

### Households

#### 1. List All Households
Get all households.

```bash
curl -X GET "http://localhost:8000/api/households/households/" \
  -H "Authorization: Bearer {access_token}"
```

**With filters:**
```bash
curl -X GET "http://localhost:8000/api/households/households/?flat=1&status=active" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 2. Create a Household
Register a new household.

```bash
curl -X POST "http://localhost:8000/api/households/households/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {access_token}" \
  -d '{
    "flat": 1,
    "name": "Doe Family Household",
    "status": "active",
    "meal_cutoff_hour": 18,
    "menu_change_cutoff_hour": 20
  }'
```

---

#### 3. Retrieve a Household
Get details of a specific household.

```bash
curl -X GET "http://localhost:8000/api/households/households/{household_id}/" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 4. Update a Household
Modify household details.

```bash
curl -X PATCH "http://localhost:8000/api/households/households/{household_id}/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {access_token}" \
  -d '{
    "name": "Updated Household Name",
    "meal_cutoff_hour": 19
  }'
```

---

#### 5. Delete a Household
Remove a household.

```bash
curl -X DELETE "http://localhost:8000/api/households/households/{household_id}/" \
  -H "Authorization: Bearer {access_token}"
```

---

### Household Members

#### 1. List All Household Members
Get all members of all households.

```bash
curl -X GET "http://localhost:8000/api/households/household-members/" \
  -H "Authorization: Bearer {access_token}"
```

**Filter by status:**
```bash
curl -X GET "http://localhost:8000/api/households/household-members/?status=active" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 2. Add a Member to a Household
Register a new household member.

```bash
curl -X POST "http://localhost:8000/api/households/household-members/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {access_token}" \
  -d '{
    "household": 1,
    "user": 2,
    "status": "active",
    "join_date": "2024-01-01",
    "contribution_percentage": 100.00
  }'
```

---

#### 3. Retrieve a Household Member
Get details of a specific member.

```bash
curl -X GET "http://localhost:8000/api/households/household-members/{member_id}/" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 4. Update a Household Member
Modify member details.

```bash
curl -X PATCH "http://localhost:8000/api/households/household-members/{member_id}/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {access_token}" \
  -d '{
    "status": "inactive",
    "contribution_percentage": 50.00
  }'
```

---

#### 5. Delete a Household Member
Remove a member from a household.

```bash
curl -X DELETE "http://localhost:8000/api/households/household-members/{member_id}/" \
  -H "Authorization: Bearer {access_token}"
```

---

### Household Managers

#### 1. List All Household Managers
Get all household managers.

```bash
curl -X GET "http://localhost:8000/api/households/household-managers/" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 2. Assign a Manager to a Household
Assign a member as a household manager.

```bash
curl -X POST "http://localhost:8000/api/households/household-managers/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {access_token}" \
  -d '{
    "household": 1,
    "member": 1,
    "is_active": true
  }'
```

---

#### 3. Retrieve a Household Manager
Get details of a specific manager assignment.

```bash
curl -X GET "http://localhost:8000/api/households/household-managers/{manager_id}/" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 4. Update a Household Manager
Modify manager assignment.

```bash
curl -X PATCH "http://localhost:8000/api/households/household-managers/{manager_id}/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {access_token}" \
  -d '{
    "is_active": false
  }'
```

---

#### 5. Delete a Household Manager
Remove a manager assignment.

```bash
curl -X DELETE "http://localhost:8000/api/households/household-managers/{manager_id}/" \
  -H "Authorization: Bearer {access_token}"
```

---

## Permissions Management

### Roles

#### 1. List All Roles
Get all roles.

```bash
curl -X GET "http://localhost:8000/api/permissions/roles/" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 2. Create a Role
Add a new role.

```bash
curl -X POST "http://localhost:8000/api/permissions/roles/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {access_token}" \
  -d '{
    "name": "household_manager",
    "description": "Role for managing household operations"
  }'
```

---

#### 3. Retrieve a Role
Get details of a specific role.

```bash
curl -X GET "http://localhost:8000/api/permissions/roles/{role_id}/" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 4. Update a Role
Modify role details.

```bash
curl -X PATCH "http://localhost:8000/api/permissions/roles/{role_id}/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {access_token}" \
  -d '{
    "description": "Updated role description"
  }'
```

---

#### 5. Delete a Role
Remove a role.

```bash
curl -X DELETE "http://localhost:8000/api/permissions/roles/{role_id}/" \
  -H "Authorization: Bearer {access_token}"
```

---

### Permissions

#### 1. List All Permissions
Get all permissions.

```bash
curl -X GET "http://localhost:8000/api/permissions/permissions/" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 2. Create a Permission
Add a new permission.

```bash
curl -X POST "http://localhost:8000/api/permissions/permissions/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {access_token}" \
  -d '{
    "name": "can_create_bill",
    "description": "Permission to create bills",
    "code": "create_bill"
  }'
```

---

#### 3. Retrieve a Permission
Get details of a specific permission.

```bash
curl -X GET "http://localhost:8000/api/permissions/permissions/{permission_id}/" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 4. Update a Permission
Modify permission details.

```bash
curl -X PATCH "http://localhost:8000/api/permissions/permissions/{permission_id}/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {access_token}" \
  -d '{
    "description": "Updated permission description"
  }'
```

---

#### 5. Delete a Permission
Remove a permission.

```bash
curl -X DELETE "http://localhost:8000/api/permissions/permissions/{permission_id}/" \
  -H "Authorization: Bearer {access_token}"
```

---

### Role Permissions

#### 1. List All Role Permissions
Get all role-permission assignments.

```bash
curl -X GET "http://localhost:8000/api/permissions/role-permissions/" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 2. Assign Permission to Role
Grant a permission to a role.

```bash
curl -X POST "http://localhost:8000/api/permissions/role-permissions/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {access_token}" \
  -d '{
    "role": 1,
    "permission": 1
  }'
```

---

#### 3. Retrieve Role Permission
Get details of a role-permission assignment.

```bash
curl -X GET "http://localhost:8000/api/permissions/role-permissions/{assignment_id}/" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 4. Delete Role Permission
Remove a permission from a role.

```bash
curl -X DELETE "http://localhost:8000/api/permissions/role-permissions/{assignment_id}/" \
  -H "Authorization: Bearer {access_token}"
```

---

### Role Assignments

#### 1. List All Role Assignments
Get all user-role assignments.

```bash
curl -X GET "http://localhost:8000/api/permissions/role-assignments/" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 2. Assign Role to User
Grant a role to a user.

```bash
curl -X POST "http://localhost:8000/api/permissions/role-assignments/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {access_token}" \
  -d '{
    "user": 1,
    "role": 1,
    "is_active": true
  }'
```

---

#### 3. Retrieve Role Assignment
Get details of a user-role assignment.

```bash
curl -X GET "http://localhost:8000/api/permissions/role-assignments/{assignment_id}/" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 4. Update Role Assignment
Modify assignment details.

```bash
curl -X PATCH "http://localhost:8000/api/permissions/role-assignments/{assignment_id}/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {access_token}" \
  -d '{
    "is_active": false
  }'
```

---

#### 5. Delete Role Assignment
Remove a role from a user.

```bash
curl -X DELETE "http://localhost:8000/api/permissions/role-assignments/{assignment_id}/" \
  -H "Authorization: Bearer {access_token}"
```

---

## Rents Management

### Rent Cycles

#### 1. List All Rent Cycles
Get all rent billing cycles.

```bash
curl -X GET "http://localhost:8000/api/rents/rent-cycles/" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 2. Create a Rent Cycle
Register a new rent cycle.

```bash
curl -X POST "http://localhost:8000/api/rents/rent-cycles/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {access_token}" \
  -d '{
    "rental_agreement": 1,
    "start_date": "2024-01-01",
    "end_date": "2024-01-31",
    "total_rent": 15000.00,
    "status": "active"
  }'
```

---

#### 3. Retrieve a Rent Cycle
Get details of a specific rent cycle.

```bash
curl -X GET "http://localhost:8000/api/rents/rent-cycles/{cycle_id}/" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 4. Update a Rent Cycle
Modify rent cycle details.

```bash
curl -X PATCH "http://localhost:8000/api/rents/rent-cycles/{cycle_id}/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {access_token}" \
  -d '{
    "status": "completed"
  }'
```

---

#### 5. Delete a Rent Cycle
Remove a rent cycle.

```bash
curl -X DELETE "http://localhost:8000/api/rents/rent-cycles/{cycle_id}/" \
  -H "Authorization: Bearer {access_token}"
```

---

### Rent Splits

#### 1. List All Rent Splits
Get all rent splits among household members.

```bash
curl -X GET "http://localhost:8000/api/rents/rent-splits/" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 2. Create a Rent Split
Assign rent portion to a household member.

```bash
curl -X POST "http://localhost:8000/api/rents/rent-splits/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {access_token}" \
  -d '{
    "rent_cycle": 1,
    "member": 1,
    "allocated_amount": 5000.00,
    "status": "pending"
  }'
```

---

#### 3. Retrieve a Rent Split
Get details of a specific rent split.

```bash
curl -X GET "http://localhost:8000/api/rents/rent-splits/{split_id}/" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 4. Update a Rent Split
Modify rent split details.

```bash
curl -X PATCH "http://localhost:8000/api/rents/rent-splits/{split_id}/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {access_token}" \
  -d '{
    "allocated_amount": 5500.00,
    "status": "paid"
  }'
```

---

#### 5. Delete a Rent Split
Remove a rent split.

```bash
curl -X DELETE "http://localhost:8000/api/rents/rent-splits/{split_id}/" \
  -H "Authorization: Bearer {access_token}"
```

---

## Bills Management

### Bills

#### 1. List All Bills
Get all bills.

```bash
curl -X GET "http://localhost:8000/api/bills/bills/" \
  -H "Authorization: Bearer {access_token}"
```

**Filter by status:**
```bash
curl -X GET "http://localhost:8000/api/bills/bills/?status=draft&bill_type=electricity" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 2. Create a Bill
Register a new bill.

```bash
curl -X POST "http://localhost:8000/api/bills/bills/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {access_token}" \
  -d '{
    "household": 1,
    "bill_type": "electricity",
    "title": "Electricity Bill - January 2024",
    "billing_month": 1,
    "billing_year": 2024,
    "amount": 2500.00,
    "due_date": "2024-02-05",
    "status": "draft",
    "notes": "Regular monthly electricity bill"
  }'
```

---

#### 3. Retrieve a Bill
Get details of a specific bill.

```bash
curl -X GET "http://localhost:8000/api/bills/bills/{bill_id}/" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 4. Update a Bill
Modify bill details.

```bash
curl -X PATCH "http://localhost:8000/api/bills/bills/{bill_id}/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {access_token}" \
  -d '{
    "amount": 2600.00,
    "status": "published"
  }'
```

---

#### 5. Delete a Bill
Remove a bill.

```bash
curl -X DELETE "http://localhost:8000/api/bills/bills/{bill_id}/" \
  -H "Authorization: Bearer {access_token}"
```

---

### Bill Splits

#### 1. List All Bill Splits
Get all bill splits among household members.

```bash
curl -X GET "http://localhost:8000/api/bills/bill-splits/" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 2. Create a Bill Split
Assign bill portion to a household member.

```bash
curl -X POST "http://localhost:8000/api/bills/bill-splits/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {access_token}" \
  -d '{
    "bill": 1,
    "member": 1,
    "amount": 1250.00,
    "is_paid": false
  }'
```

---

#### 3. Retrieve a Bill Split
Get details of a specific bill split.

```bash
curl -X GET "http://localhost:8000/api/bills/bill-splits/{split_id}/" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 4. Update a Bill Split
Modify bill split details.

```bash
curl -X PATCH "http://localhost:8000/api/bills/bill-splits/{split_id}/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {access_token}" \
  -d '{
    "amount": 1300.00,
    "is_paid": true
  }'
```

---

#### 5. Delete a Bill Split
Remove a bill split.

```bash
curl -X DELETE "http://localhost:8000/api/bills/bill-splits/{split_id}/" \
  -H "Authorization: Bearer {access_token}"
```

---

## Food Management

### Products

#### 1. List All Products
Get all food products.

```bash
curl -X GET "http://localhost:8000/api/food/products/" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 2. Create a Product
Add a new food product.

```bash
curl -X POST "http://localhost:8000/api/food/products/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {access_token}" \
  -d '{
    "name": "Rice",
    "unit": "kg",
    "default_unit_price": 50.00,
    "is_active": true
  }'
```

---

#### 3. Retrieve a Product
Get details of a specific product.

```bash
curl -X GET "http://localhost:8000/api/food/products/{product_id}/" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 4. Update a Product
Modify product details.

```bash
curl -X PATCH "http://localhost:8000/api/food/products/{product_id}/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {access_token}" \
  -d '{
    "default_unit_price": 55.00
  }'
```

---

#### 5. Delete a Product
Remove a product.

```bash
curl -X DELETE "http://localhost:8000/api/food/products/{product_id}/" \
  -H "Authorization: Bearer {access_token}"
```

---

### Food Purchases

#### 1. List All Food Purchases
Get all food purchase records.

```bash
curl -X GET "http://localhost:8000/api/food/food-purchases/" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 2. Record a Food Purchase
Add a food purchase record.

```bash
curl -X POST "http://localhost:8000/api/food/food-purchases/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {access_token}" \
  -d '{
    "household": 1,
    "product": 1,
    "purchased_by": 1,
    "quantity": 10.5,
    "unit_price": 50.00,
    "purchased_at": "2024-01-15T10:30:00Z",
    "note": "Weekly grocery purchase"
  }'
```

---

#### 3. Retrieve a Food Purchase
Get details of a specific purchase.

```bash
curl -X GET "http://localhost:8000/api/food/food-purchases/{purchase_id}/" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 4. Update a Food Purchase
Modify purchase details.

```bash
curl -X PATCH "http://localhost:8000/api/food/food-purchases/{purchase_id}/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {access_token}" \
  -d '{
    "quantity": 11.0,
    "note": "Updated quantity"
  }'
```

---

#### 5. Delete a Food Purchase
Remove a purchase record.

```bash
curl -X DELETE "http://localhost:8000/api/food/food-purchases/{purchase_id}/" \
  -H "Authorization: Bearer {access_token}"
```

---

### Meal Schedules

#### 1. List All Meal Schedules
Get all meal schedules.

```bash
curl -X GET "http://localhost:8000/api/food/meal-schedules/" \
  -H "Authorization: Bearer {access_token}"
```

**Filter by date:**
```bash
curl -X GET "http://localhost:8000/api/food/meal-schedules/?meal_date=2024-01-15" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 2. Create a Meal Schedule
Plan a meal for a date.

```bash
curl -X POST "http://localhost:8000/api/food/meal-schedules/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {access_token}" \
  -d '{
    "household": 1,
    "meal_date": "2024-01-20",
    "meal_type": "breakfast",
    "menu": "Eggs, Bread, Tea, Juice"
  }'
```

---

#### 3. Retrieve a Meal Schedule
Get details of a specific meal schedule.

```bash
curl -X GET "http://localhost:8000/api/food/meal-schedules/{schedule_id}/" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 4. Update a Meal Schedule
Modify meal schedule details.

```bash
curl -X PATCH "http://localhost:8000/api/food/meal-schedules/{schedule_id}/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {access_token}" \
  -d '{
    "menu": "Pancakes, Eggs, Tea, Fresh Juice"
  }'
```

---

#### 5. Delete a Meal Schedule
Remove a meal schedule.

```bash
curl -X DELETE "http://localhost:8000/api/food/meal-schedules/{schedule_id}/" \
  -H "Authorization: Bearer {access_token}"
```

---

### Meal Opt-Ins

#### 1. List All Meal Opt-Ins
Get all meal opt-in records.

```bash
curl -X GET "http://localhost:8000/api/food/meal-opt-ins/" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 2. Opt-In Member to Meal
Register member participation in a meal.

```bash
curl -X POST "http://localhost:8000/api/food/meal-opt-ins/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {access_token}" \
  -d '{
    "schedule": 1,
    "member": 1,
    "status": "opted_in",
    "quantity": 1.0
  }'
```

---

#### 3. Retrieve a Meal Opt-In
Get details of a specific opt-in.

```bash
curl -X GET "http://localhost:8000/api/food/meal-opt-ins/{optin_id}/" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 4. Update a Meal Opt-In
Modify opt-in details.

```bash
curl -X PATCH "http://localhost:8000/api/food/meal-opt-ins/{optin_id}/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {access_token}" \
  -d '{
    "status": "opted_out",
    "quantity": 0.5
  }'
```

---

#### 5. Delete a Meal Opt-In
Remove a meal opt-in.

```bash
curl -X DELETE "http://localhost:8000/api/food/meal-opt-ins/{optin_id}/" \
  -H "Authorization: Bearer {access_token}"
```

---

### Meal Costs

#### 1. List All Meal Costs
Get all meal cost calculations.

```bash
curl -X GET "http://localhost:8000/api/food/meal-costs/" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 2. Calculate Meal Cost
Calculate and record meal cost.

```bash
curl -X POST "http://localhost:8000/api/food/meal-costs/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {access_token}" \
  -d '{
    "schedule": 1,
    "total_cost": 500.00,
    "cost_per_unit": 50.00
  }'
```

---

#### 3. Retrieve Meal Cost
Get details of a specific meal cost.

```bash
curl -X GET "http://localhost:8000/api/food/meal-costs/{cost_id}/" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 4. Update Meal Cost
Modify meal cost details.

```bash
curl -X PATCH "http://localhost:8000/api/food/meal-costs/{cost_id}/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {access_token}" \
  -d '{
    "total_cost": 550.00,
    "cost_per_unit": 55.00
  }'
```

---

#### 5. Delete Meal Cost
Remove a meal cost record.

```bash
curl -X DELETE "http://localhost:8000/api/food/meal-costs/{cost_id}/" \
  -H "Authorization: Bearer {access_token}"
```

---

## Payments Management

### Dues

#### 1. List All Dues
Get all outstanding dues.

```bash
curl -X GET "http://localhost:8000/api/payments/dues/" \
  -H "Authorization: Bearer {access_token}"
```

**Filter by status:**
```bash
curl -X GET "http://localhost:8000/api/payments/dues/?status=pending" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 2. Create a Due
Register a new outstanding amount.

```bash
curl -X POST "http://localhost:8000/api/payments/dues/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {access_token}" \
  -d '{
    "member": 1,
    "due_type": "rent",
    "amount": 15000.00,
    "due_date": "2024-02-05",
    "status": "pending",
    "note": "January rent for flat 501"
  }'
```

---

#### 3. Retrieve a Due
Get details of a specific due.

```bash
curl -X GET "http://localhost:8000/api/payments/dues/{due_id}/" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 4. Update a Due
Modify due details.

```bash
curl -X PATCH "http://localhost:8000/api/payments/dues/{due_id}/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {access_token}" \
  -d '{
    "status": "paid",
    "paid_at": "2024-01-20T12:00:00Z"
  }'
```

---

#### 5. Delete a Due
Remove a due record.

```bash
curl -X DELETE "http://localhost:8000/api/payments/dues/{due_id}/" \
  -H "Authorization: Bearer {access_token}"
```

---

### Payments

#### 1. List All Payments
Get all payment records.

```bash
curl -X GET "http://localhost:8000/api/payments/payments/" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 2. Record a Payment
Add a new payment record.

```bash
curl -X POST "http://localhost:8000/api/payments/payments/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {access_token}" \
  -d '{
    "member": 1,
    "amount": 15000.00,
    "payment_date": "2024-01-20T12:00:00Z",
    "payment_method": "bank_transfer",
    "reference_number": "TXN20240120001",
    "note": "Rent payment for January"
  }'
```

---

#### 3. Retrieve a Payment
Get details of a specific payment.

```bash
curl -X GET "http://localhost:8000/api/payments/payments/{payment_id}/" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 4. Update a Payment
Modify payment details.

```bash
curl -X PATCH "http://localhost:8000/api/payments/payments/{payment_id}/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {access_token}" \
  -d '{
    "note": "Updated payment note"
  }'
```

---

#### 5. Delete a Payment
Remove a payment record.

```bash
curl -X DELETE "http://localhost:8000/api/payments/payments/{payment_id}/" \
  -H "Authorization: Bearer {access_token}"
```

---

### Payment Allocations

#### 1. List All Payment Allocations
Get all payment allocations to dues.

```bash
curl -X GET "http://localhost:8000/api/payments/payment-allocations/" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 2. Allocate Payment to Due
Allocate a payment against a due.

```bash
curl -X POST "http://localhost:8000/api/payments/payment-allocations/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {access_token}" \
  -d '{
    "payment": 1,
    "due": 1,
    "allocated_amount": 15000.00
  }'
```

---

#### 3. Retrieve a Payment Allocation
Get details of a specific allocation.

```bash
curl -X GET "http://localhost:8000/api/payments/payment-allocations/{allocation_id}/" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 4. Update a Payment Allocation
Modify allocation details.

```bash
curl -X PATCH "http://localhost:8000/api/payments/payment-allocations/{allocation_id}/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {access_token}" \
  -d '{
    "allocated_amount": 14500.00
  }'
```

---

#### 5. Delete a Payment Allocation
Remove an allocation.

```bash
curl -X DELETE "http://localhost:8000/api/payments/payment-allocations/{allocation_id}/" \
  -H "Authorization: Bearer {access_token}"
```

---

## Decisions Management

### Manager Decisions

#### 1. List All Manager Decisions
Get all decisions made by managers.

```bash
curl -X GET "http://localhost:8000/api/decisions/manager-decisions/" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 2. Create a Manager Decision
Propose a new decision for household voting.

```bash
curl -X POST "http://localhost:8000/api/decisions/manager-decisions/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {access_token}" \
  -d '{
    "household": 1,
    "proposed_by": 1,
    "title": "Change meal schedule timing",
    "description": "Proposal to change meal timing from 18:00 to 19:00",
    "decision_date": "2024-01-20",
    "status": "pending"
  }'
```

---

#### 3. Retrieve a Manager Decision
Get details of a specific decision.

```bash
curl -X GET "http://localhost:8000/api/decisions/manager-decisions/{decision_id}/" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 4. Update a Manager Decision
Modify decision details.

```bash
curl -X PATCH "http://localhost:8000/api/decisions/manager-decisions/{decision_id}/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {access_token}" \
  -d '{
    "status": "approved"
  }'
```

---

#### 5. Delete a Manager Decision
Remove a decision.

```bash
curl -X DELETE "http://localhost:8000/api/decisions/manager-decisions/{decision_id}/" \
  -H "Authorization: Bearer {access_token}"
```

---

### Manager Votes

#### 1. List All Manager Votes
Get all votes on manager decisions.

```bash
curl -X GET "http://localhost:8000/api/decisions/manager-votes/" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 2. Cast a Vote
Register a vote on a decision.

```bash
curl -X POST "http://localhost:8000/api/decisions/manager-votes/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {access_token}" \
  -d '{
    "decision": 1,
    "voter": 1,
    "vote_choice": "yes",
    "comment": "Agree with the proposal"
  }'
```

---

#### 3. Retrieve a Vote
Get details of a specific vote.

```bash
curl -X GET "http://localhost:8000/api/decisions/manager-votes/{vote_id}/" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 4. Update a Vote
Modify voted details.

```bash
curl -X PATCH "http://localhost:8000/api/decisions/manager-votes/{vote_id}/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {access_token}" \
  -d '{
    "vote_choice": "no",
    "comment": "Changed my mind"
  }'
```

---

#### 5. Delete a Vote
Remove a vote.

```bash
curl -X DELETE "http://localhost:8000/api/decisions/manager-votes/{vote_id}/" \
  -H "Authorization: Bearer {access_token}"
```

---

## Services Management

### Service Providers

#### 1. List All Service Providers
Get all registered service providers.

```bash
curl -X GET "http://localhost:8000/api/services/service-providers/" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 2. Register a Service Provider
Add a new service provider.

```bash
curl -X POST "http://localhost:8000/api/services/service-providers/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {access_token}" \
  -d '{
    "name": "ABC Plumbing Services",
    "service_type": "plumbing",
    "contact_person": "Mr. Ahmed",
    "phone": "+8801700000000",
    "email": "abc@plumbing.com",
    "address": "123 Main St, Dhaka",
    "is_active": true
  }'
```

---

#### 3. Retrieve a Service Provider
Get details of a specific service provider.

```bash
curl -X GET "http://localhost:8000/api/services/service-providers/{provider_id}/" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 4. Update a Service Provider
Modify service provider details.

```bash
curl -X PATCH "http://localhost:8000/api/services/service-providers/{provider_id}/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {access_token}" \
  -d '{
    "phone": "+8801700000001",
    "email": "newemail@plumbing.com"
  }'
```

---

#### 5. Delete a Service Provider
Remove a service provider record.

```bash
curl -X DELETE "http://localhost:8000/api/services/service-providers/{provider_id}/" \
  -H "Authorization: Bearer {access_token}"
```

---

### Service Requests

#### 1. List All Service Requests
Get all service requests.

```bash
curl -X GET "http://localhost:8000/api/services/service-requests/" \
  -H "Authorization: Bearer {access_token}"
```

**Filter by status:**
```bash
curl -X GET "http://localhost:8000/api/services/service-requests/?status=pending" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 2. Create a Service Request
Submit a service request.

```bash
curl -X POST "http://localhost:8000/api/services/service-requests/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {access_token}" \
  -d '{
    "household": 1,
    "service_provider": 1,
    "service_type": "plumbing",
    "title": "Water leak in bathroom",
    "description": "There is a minor water leak in the bathroom tap",
    "requested_by": 1,
    "requested_date": "2024-01-15T10:00:00Z",
    "status": "pending"
  }'
```

---

#### 3. Retrieve a Service Request
Get details of a specific service request.

```bash
curl -X GET "http://localhost:8000/api/services/service-requests/{request_id}/" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 4. Update a Service Request
Modify service request details.

```bash
curl -X PATCH "http://localhost:8000/api/services/service-requests/{request_id}/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {access_token}" \
  -d '{
    "status": "completed",
    "completion_date": "2024-01-16T14:00:00Z"
  }'
```

---

#### 5. Delete a Service Request
Remove a service request.

```bash
curl -X DELETE "http://localhost:8000/api/services/service-requests/{request_id}/" \
  -H "Authorization: Bearer {access_token}"
```

---

## Audit Management

### Audit Logs

#### 1. List All Audit Logs
Get all audit logs.

```bash
curl -X GET "http://localhost:8000/api/audit/audit-logs/" \
  -H "Authorization: Bearer {access_token}"
```

**Filter by date range:**
```bash
curl -X GET "http://localhost:8000/api/audit/audit-logs/?created_at__gte=2024-01-01&created_at__lte=2024-01-31" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 2. Retrieve an Audit Log
Get details of a specific audit log entry.

```bash
curl -X GET "http://localhost:8000/api/audit/audit-logs/{log_id}/" \
  -H "Authorization: Bearer {access_token}"
```

---

## Notifications Management

### Notifications

#### 1. List All Notifications
Get all notifications for the user.

```bash
curl -X GET "http://localhost:8000/api/notifications/notifications/" \
  -H "Authorization: Bearer {access_token}"
```

**Filter unread notifications:**
```bash
curl -X GET "http://localhost:8000/api/notifications/notifications/?is_read=false" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 2. Retrieve a Notification
Get details of a specific notification.

```bash
curl -X GET "http://localhost:8000/api/notifications/notifications/{notification_id}/" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 3. Mark Notification as Read
Update notification read status.

```bash
curl -X PATCH "http://localhost:8000/api/notifications/notifications/{notification_id}/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {access_token}" \
  -d '{
    "is_read": true
  }'
```

---

#### 4. Delete a Notification
Remove a notification.

```bash
curl -X DELETE "http://localhost:8000/api/notifications/notifications/{notification_id}/" \
  -H "Authorization: Bearer {access_token}"
```

---

### Notification Preferences

#### 1. List All Notification Preferences
Get all notification preferences.

```bash
curl -X GET "http://localhost:8000/api/notifications/notification-preferences/" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 2. Set Notification Preferences
Configure notification preferences for a user.

```bash
curl -X POST "http://localhost:8000/api/notifications/notification-preferences/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {access_token}" \
  -d '{
    "user": 1,
    "notification_type": "bill_reminder",
    "is_enabled": true
  }'
```

---

#### 3. Retrieve Notification Preferences
Get details of specific preferences.

```bash
curl -X GET "http://localhost:8000/api/notifications/notification-preferences/{preference_id}/" \
  -H "Authorization: Bearer {access_token}"
```

---

#### 4. Update Notification Preferences
Modify notification preferences.

```bash
curl -X PATCH "http://localhost:8000/api/notifications/notification-preferences/{preference_id}/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {access_token}" \
  -d '{
    "is_enabled": false
  }'
```

---

#### 5. Delete Notification Preferences
Remove a preference setting.

```bash
curl -X DELETE "http://localhost:8000/api/notifications/notification-preferences/{preference_id}/" \
  -H "Authorization: Bearer {access_token}"
```

---

## Common Response Formats

### Success Response (List)
```json
{
  "count": 10,
  "next": "http://localhost:8000/api/path/?page=2",
  "previous": null,
  "results": [
    {
      "id": 1,
      "field1": "value1",
      "field2": "value2"
    }
  ]
}
```

### Success Response (Detail)
```json
{
  "id": 1,
  "field1": "value1",
  "field2": "value2",
  "created_at": "2024-01-15T10:30:00Z",
  "updated_at": "2024-01-15T11:45:00Z"
}
```

### Error Response
```json
{
  "detail": "Error message describing what went wrong"
}
```

### Validation Error Response
```json
{
  "field_name": [
    "Error detail for this field"
  ]
}
```

---

## Authentication Tips

1. **Save your tokens**: After login, save the access and refresh tokens
2. **Token expiration**: Access tokens expire after 60 minutes by default
3. **Refresh token**: Use the refresh token to get a new access token
4. **Include in headers**: Always include `Authorization: Bearer {access_token}` in authenticated requests

---

## Rate Limiting

- Default rate limiting is implemented to prevent abuse
- Adjust in settings if needed for your use case

---

## API Documentation

- **Swagger UI**: http://localhost:8000/api/docs/swagger/
- **ReDoc**: http://localhost:8000/api/docs/redoc/
- **OpenAPI Schema**: http://localhost:8000/api/schema/

---

## Common HTTP Status Codes

- `200 OK` - Request successful
- `201 Created` - Resource successfully created
- `204 No Content` - Successfully deleted or updated (no response body)
- `400 Bad Request` - Invalid request data
- `401 Unauthorized` - Missing or invalid authentication
- `403 Forbidden` - User doesn't have permission
- `404 Not Found` - Resource not found
- `500 Internal Server Error` - Server error

---

*Last Updated: May 13, 2026*

