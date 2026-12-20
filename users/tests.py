from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

User = get_user_model()


class UserCRUDTests(TestCase):
    def setUp(self):
        self.user1 = User.objects.create_user(
            username="usuario1",
            first_name="Ana",
            last_name="Perez",
            password="ClaveSegura123!",
        )
        self.user2 = User.objects.create_user(
            username="usuario2",
            first_name="Luis",
            last_name="Gomez",
            password="ClaveSegura123!",
        )

    def test_user_list_public(self):
        response = self.client.get(reverse("users:list"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "usuario1")
        self.assertContains(response, "usuario2")

    def test_user_register_and_unique_username(self):
        response = self.client.post(
            reverse("users:create"),
            {
                "first_name": "Maria",
                "last_name": "Lopez",
                "username": "maria",
                "password1": "ClaveSegura123!",
                "password2": "ClaveSegura123!",
            },
            follow=True,
        )
        self.assertRedirects(response, reverse("users:login"))
        self.assertContains(response, "Usuario registrado con éxito")
        self.assertTrue(User.objects.filter(username="maria").exists())

        dup = self.client.post(
            reverse("users:create"),
            {
                "first_name": "Otra",
                "last_name": "Maria",
                "username": "maria",
                "password1": "ClaveSegura123!",
                "password2": "ClaveSegura123!",
            },
        )
        self.assertEqual(dup.status_code, 200)
        self.assertContains(dup, "ya existe")

    def test_login_and_logout(self):
        login_res = self.client.post(
            reverse("users:login"),
            {"username": "usuario1", "password": "ClaveSegura123!"},
            follow=True,
        )
        self.assertRedirects(login_res, "/")
        self.assertContains(login_res, "Has iniciado sesión")

        logout_res = self.client.post(reverse("users:logout"), follow=True)
        self.assertRedirects(logout_res, "/")
        self.assertContains(logout_res, "Has cerrado sesión")

    def test_update_own_user(self):
        self.client.force_login(self.user1)
        response = self.client.post(
            reverse("users:update", args=[self.user1.pk]),
            {
                "first_name": "Ana Maria",
                "last_name": "Perez",
                "username": "usuario1",
            },
            follow=True,
        )
        self.assertRedirects(response, reverse("users:list"))
        self.assertContains(response, "Usuario actualizado con éxito")
        self.user1.refresh_from_db()
        self.assertEqual(self.user1.first_name, "Ana Maria")

    def test_cannot_update_or_delete_other_user(self):
        self.client.force_login(self.user1)
        upd = self.client.get(reverse("users:update", args=[self.user2.pk]), follow=True)
        self.assertRedirects(upd, reverse("users:list"))
        self.assertContains(upd, "No tienes permisos para editar")

        dele = self.client.post(reverse("users:delete", args=[self.user2.pk]), follow=True)
        self.assertRedirects(dele, reverse("users:list"))
        self.assertContains(dele, "No tienes permisos para editar")
        self.assertTrue(User.objects.filter(pk=self.user2.pk).exists())

    def test_delete_own_user(self):
        self.client.force_login(self.user1)
        response = self.client.post(
            reverse("users:delete", args=[self.user1.pk]),
            follow=True,
        )
        self.assertRedirects(response, reverse("users:list"))
        self.assertContains(response, "Usuario eliminado con éxito")
        self.assertFalse(User.objects.filter(pk=self.user1.pk).exists())