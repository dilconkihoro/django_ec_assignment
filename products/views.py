from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Product, Category


def product_list(request):
    """View to display all products"""
    products = Product.objects.all().select_related('category')
    return render(request, 'products/product_list.html', {'products': products})


def add_product(request):
    """View to add a new product"""
    if request.method == 'POST':
        # Get form data
        name = request.POST.get('name')
        category_id = request.POST.get('category')
        price = request.POST.get('price')
        description = request.POST.get('description', '')
        image = request.FILES.get('image')

        # Validate required fields
        if not name or not category_id or not price:
            messages.error(request, 'Please fill in all required fields.')
            categories = Category.objects.all()
            return render(request, 'products/add_product.html', {'categories': categories})

        try:
            category = Category.objects.get(id=category_id)
            product = Product.objects.create(
                name=name,
                category=category,
                price=price,
                description=description,
                image=image
            )
            messages.success(request, f'Product "{product.name}" added successfully!')
            return redirect('product_list')
        except Category.DoesNotExist:
            messages.error(request, 'Invalid category selected.')
        except Exception as e:
            messages.error(request, f'Error adding product: {str(e)}')

    # GET request - show form
    categories = Category.objects.all()
    return render(request, 'products/add_product.html', {'categories': categories})


def product_detail(request, product_id):
    """View to display product details (Optional Task)"""
    product = get_object_or_404(Product, id=product_id)
    return render(request, 'products/product_detail.html', {'product': product})


def add_category(request):
    """View to add a new category"""
    if request.method == 'POST':
        name = request.POST.get('name')
        description = request.POST.get('description', '')

        if not name:
            messages.error(request, 'Category name is required.')
            return render(request, 'products/add_category.html')

        try:
            category = Category.objects.create(
                name=name,
                description=description
            )
            messages.success(request, f'Category "{category.name}" added successfully!')
            return redirect('product_list')
        except Exception as e:
            messages.error(request, f'Error adding category: {str(e)}')

    return render(request, 'products/add_category.html')

