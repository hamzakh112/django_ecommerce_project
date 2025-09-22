from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import user_passes_test
from shop.models import Category, Product, Order
from shop.forms import CategoryForm, ProductForm
from django.contrib.admin.views.decorators import staff_member_required

# ✅ only allow staff (is_staff=True)
def admin_required(view_func):
    return user_passes_test(lambda u: u.is_staff)(view_func)

@admin_required
def admin_dashboard(request):
    return render(request, "dashboard/admin_dashboard.html")

@admin_required
def manage_categories(request):
    if request.method == "POST":
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("manage_categories")
    else:
        form = CategoryForm()
    categories = Category.objects.all()
    return render(request, "dashboard/manage_categories.html", {"form": form, "categories": categories})

@admin_required
def manage_products(request):
    if request.method == "POST":
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("manage_products")
    else:
        form = ProductForm()
    products = Product.objects.all()
    return render(request, "dashboard/manage_products.html", {"form": form, "products": products})

@admin_required
def manage_orders(request):
    orders = Order.objects.all().order_by("-created_at")
    return render(request, "dashboard/manage_orders.html", {"orders": orders})
@staff_member_required
def admin_dashboard(request):
    return render(request, "dashboard/admin_dashboard.html")