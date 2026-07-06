import json

from django.urls import reverse_lazy
from django.views.generic import CreateView
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.http import JsonResponse

from .forms import UserRegisterForm


class RegisterView(CreateView):
    form_class = UserRegisterForm
    template_name = "accounts/register.html"
    success_url = reverse_lazy("accounts:login")


def login_view(request):
    if request.user.is_authenticated:
        return redirect("/dashboard/")

    login_error = None

    if request.method == "POST":
        if request.content_type == "application/json":
            data = json.loads(request.body)
            email = data.get("username", "").strip()
            password = data.get("password", "")
        else:
            email = request.POST.get("username", "").strip()
            password = request.POST.get("password", "")

        user = authenticate(request, username=email, password=password)

        if user is not None:
            login(request, user)

            if request.content_type == "application/json":
                return JsonResponse({"resp": True, "redirect": "/dashboard/"})

            next_url = request.GET.get("next")
            return redirect(next_url or "/dashboard/")

        if request.content_type == "application/json":
            return JsonResponse(
                {"resp": False, "error": "Credenciales incorrectas"},
                status=400
            )

        login_error = "Correo o contraseña incorrectos. Intente nuevamente."

    return render(request, "accounts/login.html", {"login_error": login_error})