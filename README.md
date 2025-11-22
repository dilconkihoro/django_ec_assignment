# Product Model Django Project

A Django application for managing products with categories, images, and detailed information.

## Features

- ✅ Product model with all required fields
- ✅ Category model with ForeignKey relationship
- ✅ Product listing page
- ✅ Add product functionality
- ✅ Product detail page (optional task)
- ✅ Django admin integration
- ✅ Image upload support

## Installation & Setup

### 1. Create and Activate Virtual Environment

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Mac/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 4. Create Superuser (Optional - for admin access)

```bash
python manage.py createsuperuser
```

### 5. Run the Development Server

```bash
python manage.py runserver
```

The application will be available at `http://127.0.0.1:8000/`

## Project Structure

```
Product Model/
├── manage.py
├── requirements.txt
├── product_project/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── products/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── templates/
│       └── products/
│           ├── product_list.html
│           ├── add_product.html
│           └── product_detail.html
└── media/
    └── products/  (created automatically for uploaded images)
```

## Usage

1. **View Products**: Navigate to `http://127.0.0.1:8000/` to see all products
2. **Add Product**: Click "Add New Product" button or go to `http://127.0.0.1:8000/add/`
3. **Admin Panel**: Access at `http://127.0.0.1:8000/admin/` (requires superuser)
4. **Product Details**: Click "View Details" on any product card

## Models

### Category
- `name` (CharField)
- `description` (TextField, optional)
- `created_at` (DateTimeField)

### Product
- `name` (CharField, required)
- `category` (ForeignKey to Category, CASCADE delete)
- `price` (DecimalField, 2 decimal places)
- `description` (TextField, optional)
- `image` (ImageField, optional, uploads to products/)
- `created_at` (DateTimeField, auto_now_add)

## Notes

- Make sure Pillow is installed for image uploads
- Media files are served in development mode
- For production, configure proper media file serving

