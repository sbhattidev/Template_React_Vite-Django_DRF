# React_Vite + Django_DRF - Setup Guide

This project is a **First Management system** built with:

* **Backend:** Django + DRF
* **Frontend:** React + TailwindCSS
* **Database:** SQLite (default, can switch to PostgreSQL)

---

## 1️⃣ Backend Setup (Django + DRF)

### Step 1: Navigate to backend folder

```cmd
cd backend
```

### Step 2: Create virtual environment

```cmd
python -m venv venv
```

### Step 3: Activate virtual environment

* **Command Prompt:**

```cmd
venv\Scripts\activate
```

* **PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 4: Install dependencies

```cmd
pip install -r requirements.txt
```

> Make sure `requirements.txt` includes:

```
Django
djangorestframework
python-dotenv
psycopg2-binary
```

### Step 5: Apply database migrations

```cmd
python manage.py makemigrations
python manage.py migrate
```

### Step 6: (Optional) Create superuser for admin

```cmd
python manage.py createsuperuser
```

### Step 7: Run backend server

```cmd
python manage.py runserver
```

Backend API will be available at:

```
http://127.0.0.1:8000/api/Firsts/
```

Admin panel at:

```
http://127.0.0.1:8000/admin/
```

---

## 2️⃣ Frontend Setup (React + Tailwind)

### Step 1: Navigate to frontend folder

```cmd
cd First-frontend
```

### Step 2: Install dependencies

```cmd
npm install
```

### Step 3: Run development server

```cmd
npm run dev
```

Frontend will be available at (default Vite port):

```
http://localhost:5173/
```

> The frontend communicates with the backend at `http://127.0.0.1:8000/api/`.

---

## 3️⃣ Environment Variables (Optional)

### Backend `.env`

Create `backend/.env`:

```env
SECRET_KEY=your_django_secret_key
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost
DATABASE_NAME=Firstdb
DATABASE_USER=postgres
DATABASE_PASSWORD=postgres
DATABASE_HOST=127.0.0.1
DATABASE_PORT=5432
```

Load in `settings.py` with `python-dotenv`:

```python
from dotenv import load_dotenv
load_dotenv()
```

### Frontend `.env`

(Optional if you want API base URL configurable)

```
VITE_API_URL=http://127.0.0.1:8000/api
```

---

## 4️⃣ Notes

* Always **activate the backend virtual environment** before running any Django commands.
* If using PostgreSQL, update `.env` with your database credentials.
* If you change models, run:

```cmd
python manage.py makemigrations
python manage.py migrate
```

* To stop the backend server: `Ctrl + C`

---

This README ensures **anyone can setup and run both frontend & backend from scratch**.
