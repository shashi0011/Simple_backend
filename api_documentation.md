# API Documentation

Base URL: `http://127.0.0.1:8000/api/v1`

All protected routes need this header:

```
Authorization: Bearer <access_token>
```
---
## Auth APIs

### 1. Register
`POST /auth/register/`

Request body:
```json
{
  "username": "john",
  "email": "john@test.com",
  "password": "pass1234",
  "role": "user"
}
```

Response (201):
```json
{
  "id": 1,
  "username": "john",
  "email": "john@test.com",
  "role": "user"
}
```

---

### 2. Login
`POST /auth/login/`

Request body:
```json
{
  "username": "john",
  "password": "pass1234"
}
```

Response (200):
```json
{
  "refresh": "xxxxx",
  "access": "xxxxx",
  "username": "john",
  "role": "user"
}
```

---

### 3. Refresh Token
`POST /auth/login/refresh/`

Request body:
```json
{
  "refresh": "xxxxx"
}
```

Response (200):
```json
{
  "access": "xxxxx"
}
```

---

### 4. Get Profile (protected)
`GET /auth/profile/`

Response (200):
```json
{
  "id": 1,
  "username": "john",
  "email": "john@test.com",
  "role": "user"
}
```

---

## Task APIs (all protcted and JWT required)

### 5. List Tasks
`GET /tasks/`

- Normal user  gets only their own tasks
- Admin  gets all tasks from all users

Responce (200):
```json
[
  {
    "id": 1,
    "title": "My first task",
    "description": "testing",
    "status": "pending",
    "owner": "john",
    "created_at": "2026-07-01T07:13:40Z",
    "updated_at": "2026-07-01T07:13:40Z"
  }
]
```

---

### 6. Create Task
`POST /tasks/`

Request body:
```json
{
  "title": "My first task",
  "descripton": "testing task creation"
}
```

Response (201): returns the created task object

---

### 7. Get Single Task
`GET /tasks/<id>/`

Response (200): returns the task object

---

### 8. Update Task
`PUT /tasks/<id>/` or `PATCH /tasks/<id>/`

Request body (example for marking completed):
```json
{
  "status": "completed"
}
```

Response (200): returns updated task object

---

### 9. Delete Task
`DELETE /tasks/<id>/`

Response (204): no content

---

## Error Responses

| Status Code | Meaning |
|---|---|
| 400 | Validation error (bad input) |
| 401 | Not logged in / invalid token |
| 403 | Logged in but not allowed to do this action |
| 404 | Not found |

Example error:
```json
{
  "detail": "Authentication credentials were not provided."
}
```

## Postman Collection

You can import these endpoints in Postman manually by creating requests as
listed above, or use Django's browsable API by opening any of the endpoint
URLs directly in your browser after logging in through the admin panel.
