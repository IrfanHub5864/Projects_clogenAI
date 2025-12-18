from django.shortcuts import render, redirect
from .forms import ContactForm
from django.contrib import messages
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required, user_passes_test

@login_required
def contact_view(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Your message has been sent successfully!")
            return redirect("thank_you")
        else:
            messages.error(request, "Please fix the errors below.")
    else:
        form = ContactForm()

    return render(request, "contact_form.html", {"form": form})

def thank_you_view(request):
    return render(request, "thank_you.html")

def show_user(request, name):
    try:
        user = User.objects.get(username=name)
    except User.DoesNotExist:
        return HttpResponse(f"{name} not found — unauthorized user")

    if request.user.is_authenticated:
        return HttpResponse(f"Hello {name}! This user exists in the system.")
    else:
        return HttpResponse("You must be logged in to view this user.")

def register_view(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Registration successful! Please log in.")
            return redirect("login")
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = UserCreationForm()

    return render(request, "register.html", {"form": form})

# FINAL AND ONLY Dashboard
def dashboard_view(request):
    theme = request.session.get("theme", "light")
    expiry_seconds = request.session.get_expiry_age()
    return render(request, "home.html", {
        "theme": theme,
        "expiry": expiry_seconds
    })
@user_passes_test(lambda u: u.is_staff)
def staff_page(request):
    return render(request, "staff_only.html")

@login_required
def set_theme(request, theme):
    request.session["theme"] = theme
    return redirect("home")   # refresh dashboard immediately
from django.contrib.auth import logout as auth_logout
from django.shortcuts import redirect

def logout_view(request):
    auth_logout(request)
    messages.success(request, "You have been logged out.")
    return redirect("home")