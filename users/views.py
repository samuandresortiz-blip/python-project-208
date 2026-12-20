from django.contrib import messages
from django.contrib.auth import get_user_model
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.messages.views import SuccessMessageMixin
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView
from .forms import UserRegisterForm, UserUpdateForm

User = get_user_model()


class OwnerRequiredMixin(LoginRequiredMixin, UserPassesTestMixin):
    permission_denied_message = "No tienes permisos para editar"

    def test_func(self):
        return self.get_object().pk == self.request.user.pk

    def handle_no_permission(self):
        if not self.request.user.is_authenticated:
            return super().handle_no_permission()
        messages.error(self.request, "No tienes permisos para editar")
        return redirect("users:list")


class UserListView(ListView):
    model = User
    template_name = "users/list.html"
    context_object_name = "users"


class UserCreateView(SuccessMessageMixin, CreateView):
    model = User
    form_class = UserRegisterForm
    template_name = "users/form.html"
    success_url = reverse_lazy("users:login")
    success_message = "Usuario registrado con éxito"


class UserUpdateView(OwnerRequiredMixin, SuccessMessageMixin, UpdateView):
    model = User
    form_class = UserUpdateForm
    template_name = "users/form.html"
    success_url = reverse_lazy("users:list")
    success_message = "Usuario actualizado con éxito"


class UserDeleteView(OwnerRequiredMixin, DeleteView):
    model = User
    template_name = "users/confirm_delete.html"
    success_url = reverse_lazy("users:list")

    def form_valid(self, form):
        messages.success(self.request, "Usuario eliminado con éxito")
        return super().form_valid(form)


class UserLoginView(SuccessMessageMixin, LoginView):
    template_name = "users/login.html"
    success_message = "Has iniciado sesión"


class UserLogoutView(LogoutView):
    def dispatch(self, request, *args, **kwargs):
        if request.method == "POST":
            messages.info(request, "Has cerrado sesión")
        return super().dispatch(request, *args, **kwargs)
