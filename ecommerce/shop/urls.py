from django.urls import path
from . import views

urlpatterns = [
    path("", views.product_list, name="product_list"),
    path("products/<slug:slug>/", views.product_detail, name="product_detail"),
    path("categories/", views.categories_page, name="categories_page"),
    path("about/", views.about_page, name="about"),
    path("contact/", views.contact_page, name="contact"),
    path("cart/", views.cart_detail, name="cart_detail"),
    path("cart/add/<slug:slug>/", views.add_to_cart, name="add_to_cart"),
    path("cart/remove/<int:item_id>/", views.remove_from_cart, name="remove_from_cart"),
    path("cart/update/<int:item_id>/", views.update_cart, name="update_cart"),
    path("checkout/", views.checkout, name="checkout"),
    path("order/success/<int:order_id>/", views.order_success, name="order_success"),
        path("admin_dashboard/", views.admin_dashboard, name="admin_dashboard"),

    # Product Management (Admin only)
path("manage/products/", views.manage_products, name="manage_products"),
path("manage/products/add/", views.add_product, name="add_product"),
path("manage/products/edit/<int:pk>/", views.edit_product, name="edit_product"),
path("manage/products/delete/<int:pk>/", views.delete_product, name="delete_product"),



]
