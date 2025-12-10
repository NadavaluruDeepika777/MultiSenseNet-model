from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
import pandas as pd

# ----------------- Home Page -----------------
def home(request):
    return render(request, 'home.html')


# ----------------- Upload Sensor Data -----------------
def upload_file(request):
    if not request.user.is_authenticated:
        messages.warning(request, "Please login to upload data.")
        return redirect('login')

    if request.method == 'POST' and 'file' in request.FILES:
        file = request.FILES['file']
        try:
            df = pd.read_csv(file)
            temp = df['temperature'].mean()
            vib = df['vibration'].mean()
            pres = df['pressure'].mean()

            # New decision logic
            if vib > 0.6 or temp > 100 or pres > 2.0:
                result = "⚠️ Fault Detected!"
            else:
                result = "✅ Machine Condition Normal"

            # Simple Fault Prediction Logic


            return render(request, 'result.html', {'result': result})

        except Exception as e:
            messages.error(request, f"Error reading file: {e}")
            return redirect('upload')

    return render(request, 'upload.html')


# ----------------- User Login -----------------
def login_user(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            messages.success(request, f"Welcome {username}! 😊")
            return redirect('upload')
        else:
            messages.error(request, "Invalid username or password!")

    return render(request, 'auth/login.html')


# ----------------- User Registration -----------------
def register_user(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if password != confirm_password:
            messages.error(request, "Passwords do not match!")
            return redirect('register')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists!")
            return redirect('register')

        User.objects.create_user(username=username, password=password)
        messages.success(request, "Registration successful! Please login.")
        return redirect('login')

    return render(request, 'auth/register.html')

# ----------------- Logout -----------------
def logout_user(request):
    logout(request)
    messages.info(request, "Logged out successfully!")
    return redirect('login')
