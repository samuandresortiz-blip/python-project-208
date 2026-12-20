from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from .models import Status

User = get_user_model()


class StatusCRUDTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="tester", password="ClaveSegura123!")
        self.status = Status.objects.create(name="En progreso")

    def test_anonymous_redirected_to_login(self):
        for url_name, kwargs in [
            ("statuses:list", None),
            ("statuses:create", None),
            ("statuses:update", {"pk": self.status.pk}),
            ("statuses:delete", {"pk": self.status.pk}),
        ]:
            url = reverse(url_name, kwargs=kwargs) if kwargs else reverse(url_name)
            response = self.client.get(url)
            self.assertEqual(response.status_code, 302)
            self.assertIn("/login/", response["Location"])

    def test_crud_and_unique_name(self):
        self.client.force_login(self.user)
        res = self.client.post(reverse("statuses:create"), {"name": "Nuevo"}, follow=True)
        self.assertRedirects(res, reverse("statuses:list"))
        self.assertContains(res, "Estado creado con éxito")

        dup = self.client.post(reverse("statuses:create"), {"name": "Nuevo"})
        self.assertContains(dup, "ya existe")

        upd = self.client.post(
            reverse("statuses:update", args=[self.status.pk]),
            {"name": "Terminado"},
            follow=True,
        )
        self.assertRedirects(upd, reverse("statuses:list"))
        self.assertContains(upd, "Estado actualizado con éxito")

        created = Status.objects.get(name="Nuevo")
        dele = self.client.post(reverse("statuses:delete", args=[created.pk]), follow=True)
        self.assertRedirects(dele, reverse("statuses:list"))
        self.assertContains(dele, "Estado eliminado con éxito")