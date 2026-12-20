from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm, UserChangeForm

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


class UserUpdateForm(UserChangeForm):
    password = None

    class Meta:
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
