from django import forms
from apps.products.models import Product

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name', 'description', 'price', 'stock', 'image', 'category']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control'}),
            'price': forms.NumberInput(attrs={'class': 'form-control'}),
            'stock': forms.NumberInput(attrs={'class': 'form-control'}),
            'image': forms.FileInput(attrs={'class': 'form-control'}),
            'category': forms.Select(attrs={'class': 'form-control'}),
        }
        labels = {
            'name': 'Name',
            'description': 'Description',
            'price': 'Price',
            'stock': 'Stock',
            'image': 'Image',
            'category': 'Category',
        }
        error_messages = {
            'name': {
                'required': 'Name is required',
            },
            'description': {
                'required': 'Description is required',
            },
            'price': {
                'required': 'Price is required',
            },
        }
        help_texts = {
            'name': 'Enter the name of the product',
            'description': 'Enter the description of the product',
            'price': 'Enter the price of the product',
            'stock': 'Enter the stock of the product',
            'image': 'Upload the image of the product',
            'category': 'Select the category of the product',
        }
        validators = {
            'name': [validators.MinLengthValidator(3)],
            'description': [validators.MinLengthValidator(10)],
            'price': [validators.MinValueValidator(0)],
            'stock': [validators.MinValueValidator(0)],
        }
        fields_required = ['name', 'description', 'price', 'stock', 'image', 'category']
        fields_optional = []
        fields_hidden = []
        fields_readonly = []
        fields_disabled = []
        fields_required_message = 'This field is required'
        fields_optional_message = 'This field is optional'
        fields_hidden_message = 'This field is hidden'
        fields_disabled_message = 'This field is disabled'

        
__all__ = ['ProductForm']