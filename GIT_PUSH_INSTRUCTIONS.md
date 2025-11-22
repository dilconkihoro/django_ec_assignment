# Instructions to Push Project to GitHub

## Prerequisites

1. **Install Git** (if not already installed):
   - Download from: https://git-scm.com/download/win
   - Or install via winget: `winget install Git.Git`
   - Restart your terminal after installation

## Steps to Push to GitHub

### 1. Initialize Git Repository (if not already initialized)
```powershell
cd "C:\Users\USER\OneDrive\Desktop\Product Model"
git init
```

### 2. Add All Files
```powershell
git add .
```

### 3. Create Initial Commit
```powershell
git commit -m "Initial commit: Django Product Model project with Category and Product models"
```

### 4. Add Remote Repository
```powershell
git remote add origin https://github.com/dilconkihoro/django_ec_assignment.git
```

### 5. Rename Branch to Main (if needed)
```powershell
git branch -M main
```

### 6. Push to GitHub
```powershell
git push -u origin main
```

**Note:** You'll be prompted for your GitHub username and password (or personal access token).

## If You Get Authentication Errors

If you encounter authentication issues, you may need to:

1. **Use a Personal Access Token** instead of password:
   - Go to GitHub Settings → Developer settings → Personal access tokens → Tokens (classic)
   - Generate a new token with `repo` permissions
   - Use the token as your password when pushing

2. **Or use SSH** (if you have SSH keys set up):
   ```powershell
   git remote set-url origin git@github.com:dilconkihoro/django_ec_assignment.git
   git push -u origin main
   ```

## All Commands at Once

```powershell
cd "C:\Users\USER\OneDrive\Desktop\Product Model"
git init
git add .
git commit -m "Initial commit: Django Product Model project"
git remote add origin https://github.com/dilconkihoro/django_ec_assignment.git
git branch -M main
git push -u origin main
```

## Important Files to Check Before Pushing

Make sure these are in `.gitignore` (already included):
- `db.sqlite3` (database file)
- `venv/` (virtual environment)
- `__pycache__/` (Python cache)
- `media/` (uploaded files)
- `*.pyc` (compiled Python files)

