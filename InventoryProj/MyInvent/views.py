from django.shortcuts import render, redirect
from .models import Product
from .form import ProductForm

# Create your views here.


def home_view(request):
    return render(request, "home.html")


def create_Product_view(request):
    if request.method == "POST":
        form = ProductForm(request.POST)
        if form.is_valid():
            # name=form.cleaned_data['name']
            # description=form.cleaned_data['description']
            # price=form.cleaned_data['price']
            # quantity=form.cleaned_data['quantity']
            # sku='SKU'+str(Product.objects.count()+1)

            # product=Product(name=name,description=description,price=price,quantity=quantity,sku=sku)
            form.save()
            return redirect("product_list")

            form.save()
            return redirect("product_list")
    else:
        form = ProductForm()
        return render(request, "product_form.html", {"form": form})


def product_list_view(request):
    products = Product.objects.all()
    return render(request, "product_list.html", {"products": products})


def update_product_view(request, product_id):
    product = Product.objects.get(product_id=product_id)
    if request.method == "POST":
        form = ProductForm(request.POST, instance=product)
        if form.is_valid():
            form.save()
            return redirect("product_list")
    else:
        form = ProductForm(instance=product)
        return render(request, "product_form.html", {"form": form})


def delete_product_view(request, product_id):
    product = Product.objects.get(product_id=product_id)
    if request.method == "POST":
        product.delete()
        return redirect("product_list")
    return render(request, "product_confirm_delete.html", {"product": product})
