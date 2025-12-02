from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.views.decorators.csrf import csrf_exempt
from django.http import HttpResponseForbidden
from .models import Account

@login_required
def home_view(request):
    account = Account.objects.get(user=request.user)
    return render(request, "home.html", {"account": account})


def signup_view(request):
    error = None
    if request.method == "POST":
        username = request.POST.get("username")
        password1 = request.POST.get("password1")
        password2 = request.POST.get("password2")

        if not username or not password1 or not password2:
            error = "All fields are required"
        elif password1 != password2:
            error = "Passwords do not match"
        elif User.objects.filter(username=username).exists():
            error = "Username already exists"
        else:
            user = User.objects.create_user(username=username, password=password1)
            Account.objects.create(user=user, balance=1000)

            # Authenticate and login
            user = authenticate(request, username=username, password=password1)
            if user is not None:
                login(request, user)
                return redirect("transfer_secure")
            else:
                error = "Authentication failed"

    return render(request, "signup.html", {"error": error})



def login_view(request):
    error = None
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect("home")
        else:
            error = "Invalid credentials"

    return render(request, "login.html", {"error": error})




@login_required
def logout_view(request):
    logout(request)
    return redirect("login")



@login_required
def transfer_secure(request):
    account = Account.objects.get(user=request.user)
    message = None

    if request.method == "POST":
        username = request.POST.get("recipient")
        amount = int(request.POST.get("amount"))

        # Recipient exists?
        try:
            recipient_user = User.objects.get(username=username)
            recipient_account = Account.objects.get(user=recipient_user)
        except User.DoesNotExist:
            message = "Recipient does not exist!"
            return render(request, "transfer_secure.html", {
                "balance": account.balance,
                "message": message,
            })

        if recipient_user == request.user:
            message = "You cannot transfer money to yourself!"
        elif amount > account.balance:
            message = "Insufficient balance!"
        else:
            account.balance -= amount
            recipient_account.balance += amount
            account.save()
            recipient_account.save()
            message = f"Transferred ${amount} securely to {username}."

    return render(request, "transfer_secure.html", {
        "balance": account.balance,
        "message": message,
    })


@login_required
@csrf_exempt  # intentionally insecure
def transfer_insecure(request):
    account = Account.objects.get(user=request.user)
    message = None

    if request.method == "POST":
        username = request.POST.get("recipient")
        amount = int(request.POST.get("amount"))

        # Recipient exists?
        try:
            recipient_user = User.objects.get(username=username)
            recipient_account = Account.objects.get(user=recipient_user)
        except User.DoesNotExist:
            message = "Recipient does not exist!"
            return render(request, "transfer_insecure.html", {
                "balance": account.balance,
                "message": message,
            })

        if recipient_user == request.user:
            message = "You cannot transfer money to yourself!"
        elif amount > account.balance:
            message = "Insufficient balance!"
        else:
            account.balance -= amount
            recipient_account.balance += amount
            account.save()
            recipient_account.save()
            message = f"Insecure transfer of ${amount} to {username} completed."

    return render(request, "transfer_insecure.html", {
        "balance": account.balance,
        "message": message,
    })



def csrf_failure_view(request, reason=""):
    return render(request, "403.html", status=403)

