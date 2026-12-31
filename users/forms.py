from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm

User = get_user_model()


class UserRegisterForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = User
        fields = ("first_name", "last_name", "username")
        labels = {
            "first_name": "Nombre",
            "last_name": "Apellidos",
            "username": "Nombre de usuario",
        }
        error_messages = {
            "username": {
                "unique": "Este nombre de usuario ya existe.",
            }
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["password1"].label = "Contraseña"
        self.fields["password2"].label = "Contraseña (confirmación)"


class UserUpdateForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = User
        fields = ("first_name", "last_name", "username")
        labels = {
            "first_name": "Nombre",
            "last_name": "Apellidos",
            "username": "Nombre de usuario",
        }
        error_messages = {
            "username": {
                "unique": "Este nombre de usuario ya existe.",
            }
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["password1"].label = "Contraseña"
        self.fields["password1"].required = False
        self.fields["password2"].label = "Contraseña (confirmación)"
        self.fields["password2"].required = False

    def clean(self):
        cleaned_data = super().clean()
        p1 = cleaned_data.get("password1")
        p2 = cleaned_data.get("password2")
        if not p1 and not p2:
            self._errors.pop("password1", None)
            self._errors.pop("password2", None)
        return cleaned_data

    def save(self, commit=True):
        user = super().save(commit=False)
        if not self.cleaned_data.get("password1"):
            user.password = User.objects.get(pk=user.pk).password
        if commit:
            user.save()
            self.save_m2m()
        return user
