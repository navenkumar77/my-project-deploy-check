from django import forms
from .models import Product


class ProductForm(forms.ModelForm):
    # name=forms.CharField(max_length=100,label='Product Names'  )
    # description=forms.CharField()
    # price=forms.DecimalField(max_digits=10,decimal_places=2,label='Price')
    # quantity=forms.IntegerField(label='Quantity')
    # sku=forms.CharField(max_length=50,label='SKU')
    # product_id=forms.IntegerField(widget=forms.NumberInput(),required=False)

    class Meta:
        model = Product
        fields = ["product_id", "name", "description", "price", "quantity", "sku"]
        labels = {
            "name": "Product Name",
            "description": "Descriptionss",
            "price": "Price",
            "quantity": "Quantity",
            "sku": "SKU",
            "product_id": "Product ID",
        }
        widgets = {
            "name": forms.TextInput(attrs={"class": "form-control"}),
            "description": forms.Textarea(attrs={"class": "form-control"}),
            "price": forms.NumberInput(attrs={"class": "form-control", "step": "0.01"}),
            "quantity": forms.NumberInput(attrs={"class": "form-control"}),
            "sku": forms.TextInput(attrs={"class": "form-control"}),
            "product_id": forms.NumberInput(attrs={"class": "form-control"}),
        }
