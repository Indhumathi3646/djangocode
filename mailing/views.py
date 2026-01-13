from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib import messages
from django.contrib.auth.models import User
from django.core.mail import send_mail
from django.conf import settings
from .models import formdata

def login_view(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")
        try:
            user = User.objects.get(email=email)
            username = user.username
        except User.DoesNotExist:
            messages.error(request, "Email not registered")
            return render(request, "login.html")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("home")
        else:
            messages.error(request, "Invalid password")

    return render(request, "login.html")


def forgot_password(request):
    if request.method == "POST":
        email = request.POST.get("email")

        subject = "Password Information"
        message = "Your password is : htur ueid wasd"

        send_mail(
            subject,
            message,
            settings.EMAIL_HOST_USER,
            [email],
            fail_silently=False,
        )

        messages.success(request, "Email sent successfully")
        return redirect("forgot")

    return render(request, "forgot.html")
from .models import formdata
def index(req):
    return render(req, 'mailing/index.html')
def list(req):
    posts = formdata.objects.all()
    return render(req, 'mailing/list.html', {'post': posts})