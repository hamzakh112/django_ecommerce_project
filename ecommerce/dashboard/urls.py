from django.urls import path
from . import views

urlpatterns = [
    path("", views.admin_dashboard, name="admin_dashboard"),
    path("categories/", views.manage_categories, name="manage_categories"),
    path("products/", views.manage_products, name="manage_products"),
    path("orders/", views.manage_orders, name="manage_orders"),
    path("admin-dashboard/", views.admin_dashboard, name="admin_dashboard"),

]
