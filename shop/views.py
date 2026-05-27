from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Product, Category
from .forms import ProductForm

# --- PUBLIC VIEWS ---

def index(request):
    """
    Displays latest drops using 'is_available'
    """
    products = Product.objects.filter(is_available=True).order_by('-created_at')[:8]
    categories = Category.objects.all()

    context = {
        'products': products,
        'categories': categories,
    }
    return render(request, 'index.html', context)


def category_detail(request, slug):
    """
    Filtered view for specific collections.
    """
    category = get_object_or_404(Category, slug=slug)
    products = Product.objects.filter(category=category, is_available=True).order_by('-created_at')
    
    context = {
        'category': category,
        'products': products,
    }
    return render(request, 'shop/category.html', context)


def product_detail(request, slug):
    """
    Single product view with related items from the same category.
    """
    product = get_object_or_404(Product, slug=slug, is_available=True)
    related_products = Product.objects.filter(
        category=product.category, 
        is_available=True
    ).exclude(id=product.id)[:4]

    context = {
        'product': product,
        'related_products': related_products,
    }
    return render(request, 'shop/product_detail.html', context)


# --- OWNER DASHBOARD VIEWS ---

@login_required
def owner_dashboard(request):
    """
    Main management view for the shop owner.
    """
    products = Product.objects.all().order_by('-created_at')
    context = {
        'products': products,
    }
    return render(request, 'dashboard/index.html', context)


@login_required
def add_product(request):
    """
    Handle adding new inventory. Redirects to namespaced 'shop:owner_dashboard'.
    """
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Product added successfully!")
            return redirect('shop:owner_dashboard')
    else:
        form = ProductForm()
    return render(request, 'dashboard/add_product.html', {'form': form, 'title': 'Add New Product'})


@login_required
def edit_product(request, id):
    """
    Edit existing inventory details.
    """
    product = get_object_or_404(Product, id=id)
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            messages.success(request, f"{product.name} updated successfully!")
            return redirect('shop:owner_dashboard')
    else:
        form = ProductForm(instance=product)
    return render(request, 'dashboard/add_product.html', {'form': form, 'title': 'Edit Product'})


@login_required
def delete_product(request, id):
    """
    Remove a product from the database.
    """
    product = get_object_or_404(Product, id=id)
    product.delete()
    messages.warning(request, f"{product.name} has been removed from inventory.")
    return redirect('shop:owner_dashboard')


def search(request):
    """
    Keyword search across product names and descriptions.
    """
    query = request.GET.get('q', '')
    results = Product.objects.filter(is_available=True)
    
    if query:
        results = results.filter(
            name__icontains=query
        ) | results.filter(
            description__icontains=query
        )
    
    context = {
        'query': query,
        'products': results,
    }
    return render(request, 'shop/search.html', context)