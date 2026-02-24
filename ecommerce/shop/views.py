from django.shortcuts import redirect, render, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required

from .forms import CheckoutForm
from .models import Cart, CartItem, Category, Order, OrderItem, Product
from django.contrib.auth.decorators import user_passes_test

from .forms import forms

def admin_required(view_func):
    return user_passes_test(lambda u: u.is_staff)(view_func)
def product_list(request):
    category_slug = request.GET.get("category")
    products = Product.objects.all()
    if category_slug:
        products = products.filter(category__slug=category_slug)
    categories = Category.objects.all()
    context = {
        "products": products,
        "categories": categories,
        "active_category": category_slug,
    }
    return render(request, "shop/product_list.html", context)

def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug)
    return render(request, "shop/product_detail.html", {"product": product})

def categories_page(request):
    categories = Category.objects.all()
    return render(request, "shop/categories.html", {"categories": categories})

def about_page(request):
    return render(request, "shop/about.html")

def contact_page(request):
    submitted = False
    if request.method == "POST":
        submitted = True
    return render(request, "shop/contact.html", {"submitted": submitted})

def _get_cart(request):
    cart_id = request.session.get("cart_id")
    if cart_id:
        cart = Cart.objects.filter(id=cart_id).first()
        if cart:
            return cart

    cart = Cart.objects.create(user=request.user if request.user.is_authenticated else None)
    request.session["cart_id"] = cart.id
    return cart

# 👇 Ye views sirf login hone ke baad hi open honge
@login_required
def cart_detail(request):
    cart = _get_cart(request)
    return render(request, "shop/cart_detail.html", {"cart": cart})

@login_required
def add_to_cart(request, slug):
    cart = _get_cart(request)
    product = get_object_or_404(Product, slug=slug)
    item, created = CartItem.objects.get_or_create(cart=cart, product=product)
    if not created:
        item.quantity += 1
        item.save()
    return redirect("cart_detail")

@login_required
def remove_from_cart(request, item_id):
    cart = _get_cart(request)
    item = get_object_or_404(CartItem, id=item_id, cart=cart)
    item.delete()
    return redirect("cart_detail")

@login_required
def update_cart(request, item_id):
    cart = _get_cart(request)
    item = get_object_or_404(CartItem, id=item_id, cart=cart)
    if request.method == "POST":
        quantity = int(request.POST.get("quantity", 1))
        item.quantity = quantity
        item.save()
    return redirect("cart_detail")

@login_required
def checkout(request):
    cart = _get_cart(request)
    if request.method == "POST":
        form = CheckoutForm(request.POST)
        if form.is_valid():
            order = form.save(commit=False)
            order.user = request.user  # 👈 ab user hamesha authenticated hoga
            order.save()
            for item in cart.items.all():
                OrderItem.objects.create(
                    order=order,
                    product=item.product,
                    price=item.product.price,
                    quantity=item.quantity,
                )
            cart.items.all().delete()
            return redirect("order_success", order_id=order.id)
    else:
        form = CheckoutForm()
    return render(request, "shop/checkout.html", {"cart": cart, "form": form})

@login_required
def order_success(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    return render(request, "shop/order_success.html", {"order": order})
# Product form
class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ["category", "name", "slug", "description", "price", "image"]

# List products (admin only)
@admin_required
def manage_products(request):
    products = Product.objects.all()
    return render(request, "shop/manage_products.html", {"products": products})

# Add product
@admin_required
def add_product(request):
    if request.method == "POST":
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("manage_products")
    else:
        form = ProductForm()
    return render(request, "shop/product_form.html", {"form": form, "title": "Add Product"})

# Edit product
@admin_required
def edit_product(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == "POST":
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            return redirect("manage_products")
    else:
        form = ProductForm(instance=product)
    return render(request, "shop/product_form.html", {"form": form, "title": "Edit Product"})

# Delete product
@admin_required
def delete_product(request, pk):
    product = get_object_or_404(Product, pk=pk)
    product.delete()
    return redirect("manage_products")
@staff_member_required
def admin_dashboard(request):
    return render(request, "dashboard/admin_dashboard.html")
