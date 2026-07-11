import json

from django.contrib import messages
from django.contrib.auth import authenticate, login
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.contrib.auth.models import Group
from django.db.models import Q
from django.http import JsonResponse
from django.shortcuts import redirect, render
from django.urls import reverse_lazy
from django.views import View
from django.views.generic import CreateView, ListView, UpdateView

from .forms import GroupForm, ProfileForm, UserForm, UserRegisterForm
from .models import User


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
                status=400,
            )

        login_error = "Correo o contraseña incorrectos. Intente nuevamente."

    return render(request, "accounts/login.html", {"login_error": login_error})


class UserListView(PermissionRequiredMixin, ListView):
    permission_required = "accounts.view_user"
    model = User
    paginate_by = 10
    template_name = "accounts/user_list.html"
    context_object_name = "user_list"

    def get_queryset(self):
        qs = User.objects.all()
        q = self.request.GET.get("q", "").strip()

        if q:
            qs = qs.filter(
                Q(first_name__icontains=q)
                | Q(last_name__icontains=q)
                | Q(email__icontains=q)
                | Q(username__icontains=q)
            )

        return qs.order_by("-date_joined")


class UserCreateView(PermissionRequiredMixin, CreateView):
    permission_required = "accounts.add_user"
    model = User
    form_class = UserForm
    template_name = "accounts/user_form.html"
    success_url = reverse_lazy("accounts:user_list")

    def form_valid(self, form):
        messages.success(self.request, "Usuario creado correctamente.")
        return super().form_valid(form)


class UserUpdateView(PermissionRequiredMixin, UpdateView):
    permission_required = "accounts.change_user"
    model = User
    form_class = UserForm
    template_name = "accounts/user_form.html"
    success_url = reverse_lazy("accounts:user_list")
    context_object_name = "user_obj"

    def form_valid(self, form):
        messages.success(self.request, "Usuario actualizado correctamente.")
        return super().form_valid(form)


class UserDeactivateView(PermissionRequiredMixin, View):
    permission_required = "accounts.delete_user"

    def post(self, request, pk):
        user = User.objects.get(pk=pk)

        if user == request.user:
            messages.error(request, "No puedes desactivarte a ti mismo.")
            return redirect("accounts:user_list")

        user.is_active = False
        user.save(update_fields=["is_active"])

        messages.success(request, f"Usuario {user.email} desactivado correctamente.")
        return redirect("accounts:user_list")


class GroupListView(PermissionRequiredMixin, ListView):
    permission_required = "auth.view_group"
    model = Group
    paginate_by = 10
    template_name = "accounts/group_list.html"
    context_object_name = "group_list"


class GroupCreateView(PermissionRequiredMixin, CreateView):
    permission_required = "auth.add_group"
    model = Group
    form_class = GroupForm
    template_name = "accounts/group_form.html"
    success_url = reverse_lazy("accounts:group_list")

    def form_valid(self, form):
        messages.success(self.request, "Rol creado correctamente.")
        return super().form_valid(form)


class GroupUpdateView(PermissionRequiredMixin, UpdateView):
    permission_required = "auth.change_group"
    model = Group
    form_class = GroupForm
    template_name = "accounts/group_form.html"
    success_url = reverse_lazy("accounts:group_list")

    def form_valid(self, form):
        messages.success(self.request, "Rol actualizado correctamente.")
        return super().form_valid(form)


class ProfileView(LoginRequiredMixin, View):
    template_name = "accounts/profile.html"

    def get(self, request):
        form = ProfileForm(instance=request.user)
        groups = request.user.groups.all()
        return render(request, self.template_name, {"form": form, "groups": groups})

    def post(self, request):
        form = ProfileForm(request.POST, instance=request.user)

        if form.is_valid():
            form.save()
            messages.success(request, "Perfil actualizado correctamente.")
            return redirect("accounts:profile")

        groups = request.user.groups.all()
        return render(request, self.template_name, {"form": form, "groups": groups})