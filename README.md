# Global Phone Directory – Backend (Hiring Challenge)

A Django REST Framework backend for a shared global phone directory where:

- Users can **register/login**
- Import and manage **contacts**
- **Report spam** numbers
- Perform **searches** by name or phone number
- View **interaction insights** like top contacts, spam aggregates, and recent activity

---

## Setup Instructions

### 1️⃣ Create and activate virtual environment
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
2️⃣ Install dependencies
powershell
Copy code
python -m pip install --upgrade pip setuptools wheel
pip install -r app/requirements.txt
⚠️ If psycopg2-binary fails, skip it (SQLite is used for testing):
pip install django djangorestframework djangorestframework-simplejwt environs

3️⃣ Run migrations
powershell
Copy code
python app/manage.py makemigrations app
python app/manage.py migrate
4️⃣ Start development server
powershell
Copy code
python app/manage.py runserver
Your app will be live at http://127.0.0.1:8000/

🔐 Authentication
Uses JWT (JSON Web Token) via djangorestframework-simplejwt.

🧪 Example Usage (PowerShell)
Signup
powershell
Copy code
$body = @{
  first_name = "Abhishek"
  last_name  = "Bapna"
  phone_number = "9414119085"
  password = "pass12345"
  email = "test@example.com"
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://127.0.0.1:8000/api/user/signup" `
  -Method POST -ContentType "application/json" -Body $body
Login
powershell
Copy code
$login = @{
  phone_number = "9414119085"
  password = "pass12345"
} | ConvertTo-Json

$resp = Invoke-RestMethod -Uri "http://127.0.0.1:8000/api/user/login" `
  -Method POST -ContentType "application/json" -Body $login

$token = $resp.access_token
Create Contact
powershell
Copy code
$contact = @{
  first_name = "John"
  last_name  = "Doe"
  phone_number = "+91-9998887777"
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://127.0.0.1:8000/api/contact" `
  -Method POST -ContentType "application/json" `
  -Headers @{ Authorization = "Bearer $token" } `
  -Body $contact
Report Spam
powershell
Copy code
$spam = @{
  phone_number = "+91-9998887777"
  description  = "Spam call"
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://127.0.0.1:8000/api/spam" `
  -Method POST -ContentType "application/json" `
  -Headers @{ Authorization = "Bearer $token" } `
  -Body $spam
Search by Phone or Name
powershell
Copy code
Invoke-RestMethod -Uri "http://127.0.0.1:8000/api/search?q=9998887777" `
  -Method GET -Headers @{ Authorization = "Bearer $token" }

Invoke-RestMethod -Uri "http://127.0.0.1:8000/api/search?q=John" `
  -Method GET -Headers @{ Authorization = "Bearer $token" }
Search Details
powershell
Copy code
$id = "<UUID_FROM_SEARCH>"
Invoke-RestMethod -Uri "http://127.0.0.1:8000/api/search/detail/$id" `
  -Method GET -Headers @{ Authorization = "Bearer $token" }
Interaction APIs
powershell
Copy code
Invoke-RestMethod -Uri "http://127.0.0.1:8000/api/interactions/recent" `
  -Headers @{ Authorization = "Bearer $token" }

Invoke-RestMethod -Uri "http://127.0.0.1:8000/api/interactions/top?n=5" `
  -Headers @{ Authorization = "Bearer $token" }

Invoke-RestMethod -Uri "http://127.0.0.1:8000/api/interactions/spam/aggregate" `
  -Headers @{ Authorization = "Bearer $token" }
🧩 Notes
Phone numbers are normalized (last 10 digits only).

SQLite used for quick setup — no PostgreSQL required.

Duplicate spam reports handled gracefully.

All endpoints return consistent JSON.

Interaction logging doesn’t block core operations.

✅ Example Responses
Signup

json
Copy code
{
  "user": {
    "id": "a106138d-01f7-4f27-8780-6888ada96882",
    "first_name": "Abhishek",
    "phone_number": "9414119085"
  },
  "access_token": "<ACCESS_TOKEN>",
  "refresh_token": "<REFRESH_TOKEN>"
}
Search

json
Copy code
{
  "count": 1,
  "results": [
    {
      "id": "400a696c-3c54-4e03-a3fa-5f03abb1e2e2",
      "name": "John Doe",
      "is_registered": false,
      "spammed_by_count": 1,
      "phone_number": "9998887777"
    }
  ]
}
🧾 Submission Details
Repository: https://bitbucket.org/kalyanvarma/hiring-challenge/src/main/
Instructions followed:

Forked the repository

Created branch: feat/contacts-interactions

Implemented and committed new features

Opened a Pull Request into fork’s main branch

Shared PR link for submission

📅 Evaluation Criteria
Criteria	Status
Functionality	✅ Working as specified
API Responses	✅ Consistent and valid
Authentication	✅ JWT-based
Code Quality	✅ Modular & clean
Documentation	✅ Included

👨‍💻 Author
Abhishek Bapna
Hiring Challenge – SDE Intern
October 2025