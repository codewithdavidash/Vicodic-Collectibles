from django.urls import path
from . import views

app_name = 'store'

urlpatterns = [
    # --- Public Shop Routes ---
    path('', views.index, name='index'),
    path('search/', views.search, name='search'),
    path('category/<slug:slug>/', views.category_detail, name='category_detail'),
    path('product/<slug:slug>/', views.product_detail, name='product_detail'),

    # --- Owner Dashboard Routes ---
    path('dashboard/', views.owner_dashboard, name='owner_dashboard'),
    path('dashboard/product/add/', views.add_product, name='add_product'),
    path('dashboard/product/edit/<int:id>/', views.edit_product, name='edit_product'),
    path('dashboard/product/delete/<int:id>/', views.delete_product, name='delete_product'),
]