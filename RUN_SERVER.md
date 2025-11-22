# Commands to Run the Server

## ⚠️ PowerShell Execution Policy Error Fix

If you get an execution policy error, use one of these solutions:

### Solution 1: Use Command Prompt Instead (Easiest)
Open **Command Prompt** (cmd.exe) instead of PowerShell and use:
```cmd
cd "C:\Users\USER\OneDrive\Desktop\Product Model"
venv\Scripts\activate.bat
```

### Solution 2: Use activate.bat in PowerShell
```powershell
cd "C:\Users\USER\OneDrive\Desktop\Product Model"
venv\Scripts\activate.bat
```

### Solution 3: Change PowerShell Execution Policy (One-time setup)
Run PowerShell as Administrator and execute:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```
Then you can use `venv\Scripts\activate` normally.

---

## Step-by-Step Commands

### 1. Navigate to Project Directory
```powershell
cd "C:\Users\USER\OneDrive\Desktop\Product Model"
```

### 2. Activate Virtual Environment
**Option A - Using .bat file (works in both PowerShell and CMD):**
```powershell
venv\Scripts\activate.bat
```

**Option B - If execution policy is fixed:**
```powershell
venv\Scripts\activate
```

### 3. Install Dependencies (First time only)
```powershell
pip install -r requirements.txt
```

### 4. Create Database Migrations (First time only)
```powershell
python manage.py makemigrations
```

### 5. Apply Migrations (First time only)
```powershell
python manage.py migrate
```

### 6. (Optional) Create Sample Categories
```powershell
python manage.py create_sample_categories
```

### 7. Run the Development Server
```powershell
python manage.py runserver
```

## Quick Start (After Initial Setup)

```powershell
cd "C:\Users\USER\OneDrive\Desktop\Product Model"
venv\Scripts\activate.bat
python manage.py runserver
```

## Access the Application

Once the server is running, open your browser and go to:
- **Product List**: http://127.0.0.1:8000/
- **Add Product**: http://127.0.0.1:8000/add/
- **Admin Panel**: http://127.0.0.1:8000/admin/

## Stop the Server

Press `Ctrl + C` in the terminal to stop the server.
