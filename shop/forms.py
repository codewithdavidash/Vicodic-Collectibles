from django import forms
from .models import Product, Category

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        # Updated 'is_active' to 'is_available' to match your Model
        fields = ['name', 'category', 'price', 'old_price', 'main_image', 'description', 'is_available', 'is_featured']
        
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'w-full px-4 py-3 rounded-xl border border-gray-200 focus:ring-2 focus:ring-jb-wood focus:border-transparent outline-none transition-all',
                'placeholder': 'e.g. Italian Leather Loafers'
            }),
            'category': forms.Select(attrs={
                'class': 'w-full px-4 py-3 rounded-xl border border-gray-200 focus:ring-2 focus:ring-jb-wood focus:border-transparent outline-none transition-all'
            }),
            'price': forms.NumberInput(attrs={
                'class': 'w-full px-4 py-3 rounded-xl border border-gray-200 focus:ring-2 focus:ring-jb-wood focus:border-transparent outline-none transition-all',
                'placeholder': '0.00'
            }),
            'old_price': forms.NumberInput(attrs={
                'class': 'w-full px-4 py-3 rounded-xl border border-gray-200 focus:ring-2 focus:ring-jb-wood focus:border-transparent outline-none transition-all',
                'placeholder': 'Original price (optional)'
            }),
            'description': forms.Textarea(attrs={
                'class': 'w-full px-4 py-3 rounded-xl border border-gray-200 focus:ring-2 focus:ring-jb-wood focus:border-transparent outline-none transition-all',
                'rows': 4,
                'placeholder': 'Describe the material, size, and fit...'
            }),
            'main_image': forms.FileInput(attrs={
                'class': 'w-full text-sm text-gray-500 file:mr-4 file:py-2 file:px-4 file:rounded-full file:border-0 file:text-xs file:font-black file:bg-jb-wood/10 file:text-jb-wood hover:file:bg-jb-wood/20 transition-all'
            }),
            # Updated name here as well
            'is_available': forms.CheckboxInput(attrs={
                'class': 'w-5 h-5 text-jb-wood border-gray-300 rounded focus:ring-jb-wood'
            }),
            'is_featured': forms.CheckboxInput(attrs={
                'class': 'w-5 h-5 text-jb-wood border-gray-300 rounded focus:ring-jb-wood'
            }),
        }

    def __init__(self, *args, **kwargs):
        super(ProductForm, self).__init__(*args, **kwargs)
        self.fields['category'].empty_label = "Select a Category"


class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name', 'image'] # Added image field since it's in your model
        
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'w-full px-4 py-3 rounded-xl border border-gray-200 focus:ring-2 focus:ring-jb-wood focus:border-transparent outline-none transition-all',
                'placeholder': 'e.g. Luxury Footwear'
            }),
            'image': forms.FileInput(attrs={
                'class': 'w-full text-sm text-gray-500 file:mr-4 file:py-2 file:px-4 file:rounded-full file:border-0 file:text-xs file:font-black file:bg-jb-wood/10 file:text-jb-wood hover:file:bg-jb-wood/20 transition-all'
            }),
        }