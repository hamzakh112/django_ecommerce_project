from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth import get_user_model

User = get_user_model()

# Signup
def signup_view(request):
    if request.method == "POST":
        username = request.POST.get('username', '').strip()
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password', '').strip()
        first_name = request.POST.get('first_name', '').strip()

        if not username or not password:
            messages.error(request, "Username and password are required.")
            return render(request, 'accounts/signup.html')

        if User.objects.filter(username=username).exists():
            messages.error(request, "This username is already taken.")
            return render(request, 'accounts/signup.html')

        # Create user
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password,
            first_name=first_name
        )

        login(request, user)  # auto login after signup
        messages.success(request, "Account created successfully! Welcome 🎉")
        return redirect('product_list')   # 👈 signup ke baad products page

    return render(request, 'accounts/signup.html')


# Login
def login_view(request):
    if request.method == "POST":
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '').strip()

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, f"Welcome back, {username}!")
            return redirect('product_list')   # 👈 login ke baad products page
        else:
            messages.error(request, "Invalid username or password.")

    return render(request, 'accounts/login.html')


# Logout
def logout_view(request):
    logout(request)
    messages.info(request, "You have been logged out.")
    return redirect('login')


# (Optional) Dashboard
@login_required
def dashboard_view(request):
    return render(request, "accounts/dashboard.html")
