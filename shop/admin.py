from django.contrib import admin
from .models import Category, Product, ProductImage

# This allows you to add multiple images to a product on the same page
class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 3  # Gives you 3 empty slots by default to upload images

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug']
    prepopulated_fields = {'slug': ('name',)} # Automatically types the slug as you type the name

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'price', 'old_price', 'is_available', 'is_featured', 'created_at']
    list_filter = ['is_available', 'is_featured', 'category', 'created_at']
    list_editable = ['price', 'is_available', 'is_featured'] # Change price/status directly from the list view
    prepopulated_fields = {'slug': ('name',)}
    inlines = [ProductImageInline] # Adds the gallery upload section
    search_fields = ['name', 'description']
    
    # Organize the fields for a better layout
    fieldsets = (
        ('Product Info', {
            'fields': ('name', 'slug', 'category', 'description')
        }),
        ('Pricing', {
            'fields': ('price', 'old_price')
        }),
        ('Status & Media', {
            'fields': ('main_image', 'is_available', 'is_featured')
        }),
    )