from django.core.management.base import BaseCommand
from shop.models import Category, Product
from django.utils.text import slugify
import random

class Command(BaseCommand):
    help = 'Seeds the database with initial male fashion products'

    def handle(self, *args, **kwargs):
        # 1. Create Categories
        categories_data = ['Wears', 'Shoes', 'Jewelry']
        categories = {}
        for cat_name in categories_data:
            cat, created = Category.objects.get_or_create(name=cat_name)
            categories[cat_name] = cat
            self.stdout.write(f'Category "{cat_name}" ready.')

        # 2. Product Data
        products_to_create = [
            # Wears
            ("Slim-Fit Navy Chinos", "Wears", 15000, 18000),
            ("Vintage Print Short Sleeve Shirt", "Wears", 12000, 15000),
            ("Premium White Polo Shirt", "Wears", 8500, 10000),
            ("Distressed Blue Denim Jacket", "Wears", 25000, 30000),
            ("Owerri Urban Graphic Tee", "Wears", 7000, 9000),
            
            # Shoes
            ("Leather Chelsea Boots - Brown", "Shoes", 45000, 55000),
            ("Classic White Sneakers", "Shoes", 22000, 28000),
            ("Formal Black Loafers", "Shoes", 35000, 42000),
            ("Suede Desert Boots", "Shoes", 38000, 45000),
            
            # Jewelry
            ("Cuban Link Silver Chain", "Jewelry", 18000, 25000),
            ("Minimalist Gold Wristwatch", "Jewelry", 55000, 70000),
            ("Leather Braided Bracelet", "Jewelry", 5000, 7500),
            ("Silver Signet Ring", "Jewelry", 12000, 15000),
        ]

        # 3. Create Products
        for name, cat_name, price, old_price in products_to_create:
            product, created = Product.objects.get_or_create(
                name=name,
                category=categories[cat_name],
                defaults={
                    'description': f"High-quality {name} for the modern man. Available for delivery from Owerri to anywhere.",
                    'price': price,
                    'old_price': old_price,
                    'is_available': True,
                    'is_featured': random.choice([True, False]),
                    'main_image': 'products/main/placeholder.jpg' # Ensure this exists or edit in Admin
                }
            )
            if created:
                self.stdout.write(f'Product "{name}" created.')

        self.stdout.write(self.style.SUCCESS('Successfully seeded Vicodic Collectibles database!'))