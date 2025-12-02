from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.views.decorators.csrf import csrf_exempt
from .models import Account


# -----------------------------------------------------------
# HOME PAGE (User Dashboard)
# -----------------------------------------------------------
@login_required
def home_view(request):
    """
    Display the home dashboard showing the user's account info.
    Only authenticated users can access this page.
    """
    account = Account.objects.get(user=request.user)
    return render(request, "home.html", {"account": account})


# -----------------------------------------------------------
# SIGNUP VIEW
# -----------------------------------------------------------
def signup_view(request):
    """
    Handles user registration.
    - Validates username and password fields
    - Ensures password confirmation matches
    - Ensures username is not already taken
    - Creates user and account with initial balance of 1000
    - Logs in user automatically after signup
    """
    error = None

    if request.method == "POST":
        username = request.POST.get("username")
        password1 = request.POST.get("password1")
        password2 = request.POST.get("password2")

        # Validation checks
        if not username or not password1 or not password2:
            error = "All fields are required"
        elif password1 != password2:
            error = "Passwords do not match"
        elif User.objects.filter(username=username).exists():
            error = "Username already exists"
        else:
            # Create the user
            user = User.objects.create_user(username=username, password=password1)

            # Create a financial account with a starting balance
            Account.objects.create(user=user, balance=1000)

            # Authenticate the new user and log them in
            user = authenticate(request, username=username, password=password1)
            if user is not None:
                login(request, user)
                return redirect("transfer_secure")
            else:
                error = "Authentication failed"

    return render(request, "signup.html", {"error": error})


# -----------------------------------------------------------
# LOGIN VIEW
# -----------------------------------------------------------
def login_view(request):
    """
    Authenticates existing users.
    If credentials are correct → user logs in and is redirected to homepage.
    Otherwise → error message is displayed.
    """
    error = None

    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        # Authenticate the user
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)  # Start session
            return redirect("home")
        else:
            error = "Invalid credentials"

    return render(request, "login.html", {"error": error})


# -----------------------------------------------------------
# LOGOUT VIEW
# -----------------------------------------------------------
@login_required
def logout_view(request):
    """
    Logs out the current user and redirects to login page.
    """
    logout(request)
    return redirect("login")


# -----------------------------------------------------------
# SECURE TRANSFER (CSRF PROTECTED)
# -----------------------------------------------------------
@login_required
def transfer_secure(request):
    """
    Secure money transfer using Django's CSRF protection.
    This view requires a valid CSRF token to process POST requests.
    """

    account = Account.objects.get(user=request.user)
    message = None

    if request.method == "POST":
        username = request.POST.get("recipient")
        amount = int(request.POST.get("amount"))

        # Check if recipient exists
        try:
            recipient_user = User.objects.get(username=username)
            recipient_account = Account.objects.get(user=recipient_user)
        except User.DoesNotExist:
            message = "Recipient does not exist!"
            return render(request, "transfer_secure.html", {
                "balance": account.balance,
                "message": message,
            })

        # Validate transfer rules
        if recipient_user == request.user:
            message = "You cannot transfer money to yourself!"
        elif amount > account.balance:
            message = "Insufficient balance!"
        else:
            # Perform secure transfer
            account.balance -= amount
            recipient_account.balance += amount
            account.save()
            recipient_account.save()
            message = f"Transferred ${amount} securely to {username}."

    return render(request, "transfer_secure.html", {
        "balance": account.balance,
        "message": message,
    })


# -----------------------------------------------------------
# INSECURE TRANSFER (CSRF EXEMPT)
# -----------------------------------------------------------
@login_required
@csrf_exempt  # IMPORTANT: Demonstrates insecure endpoint vulnerable to CSRF
def transfer_insecure(request):
    """
    Insecure money transfer endpoint.
    This view intentionally disables CSRF protection to demonstrate
    how CSRF attacks succeed when tokens are not validated.
    """

    account = Account.objects.get(user=request.user)
    message = None

    if request.method == "POST":
        username = request.POST.get("recipient")
        amount = int(request.POST.get("amount"))

        # Check if recipient exists
        try:
            recipient_user = User.objects.get(username=username)
            recipient_account = Account.objects.get(user=recipient_user)
        except User.DoesNotExist:
            message = "Recipient does not exist!"
            return render(request, "transfer_insecure.html", {
                "balance": account.balance,
                "message": message,
            })

        # Validate transfer rules
        if recipient_user == request.user:
            message = "You cannot transfer money to yourself!"
        elif amount > account.balance:
            message = "Insufficient balance!"
        else:
            # Insecure money transfer occurs
            account.balance -= amount
            recipient_account.balance += amount
            account.save()
            recipient_account.save()
            message = f"Insecure transfer of ${amount} to {username} completed."

    return render(request, "transfer_insecure.html", {
        "balance": account.balance,
        "message": message,
    })


# -----------------------------------------------------------
# CUSTOM 403 CSRF FAILURE HANDLER
# -----------------------------------------------------------
def csrf_failure_view(request, reason=""):
    """
    Custom page displayed whenever a CSRF validation fails.
    Helps visually demonstrate that Django successfully blocks CSRF attacks.
    """
    return render(request, "403.html", status=403)
