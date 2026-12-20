from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from statuses.models import Status
from .models import Task

User = get_user_model()


class TaskCRUDTests(TestCase):
    def setUp(self):
        self.author = User.objects.create_user(username="autor", password="ClaveSegura123!")
        self.other = User.objects.create_user(username="otro", password="ClaveSegura123!")
        self.status = Status.objects.create(name="Pendiente")
        self.task = Task.objects.create(
            name="Tarea inicial",
            description="Detalle",
            status=self.status,
            author=self.author,
        )

    def test_anonymous_redirected_to_login(self):
        for url_name, kwargs in [
            ("tasks:list", None),
            ("tasks:create", None),
            ("tasks:detail", {"pk": self.task.pk}),
            ("tasks:update", {"pk": self.task.pk}),
            ("tasks:delete", {"pk": self.task.pk}),
        ]:
            url = reverse(url_name, kwargs=kwargs) if kwargs else reverse(url_name)
            res = self.client.get(url)
            self.assertEqual(res.status_code, 302)
            self.assertIn("/login/", res["Location"])

    def test_create_detail_update_and_unique_name(self):
        self.client.force_login(self.author)
        res = self.client.post(
            reverse("tasks:create"),
            {"name": "Tarea nueva", "description": "Desc", "status": self.status.pk, "executor": self.other.pk},
            follow=True,
        )
        self.assertRedirects(res, reverse("tasks:list"))
        self.assertContains(res, "Tarea creada con éxito")

        dup = self.client.post(
            reverse("tasks:create"),
            {"name": "Tarea nueva", "description": "Desc", "status": self.status.pk},
        )
        self.assertIn("ya existe", dup.content.decode("utf-8").lower())

        detail = self.client.get(reverse("tasks:detail", args=[self.task.pk]))
        self.assertEqual(detail.status_code, 200)
        self.assertContains(detail, "Tarea inicial")

        upd = self.client.post(
            reverse("tasks:update", args=[self.task.pk]),
            {"name": "Tarea editada", "description": "Nuevo", "status": self.status.pk},
            follow=True,
        )
        self.assertRedirects(upd, reverse("tasks:list"))
        self.assertContains(upd, "Tarea actualizada con éxito")

    def test_only_author_can_delete(self):
        self.client.force_login(self.other)
        res = self.client.post(reverse("tasks:delete", args=[self.task.pk]), follow=True)
        self.assertRedirects(res, reverse("tasks:list"))
        self.assertContains(res, "Solo el autor puede eliminar la tarea")
        self.assertTrue(Task.objects.filter(pk=self.task.pk).exists())

        self.client.force_login(self.author)
        dele = self.client.post(reverse("tasks:delete", args=[self.task.pk]), follow=True)
        self.assertRedirects(dele, reverse("tasks:list"))
        self.assertContains(dele, "Tarea eliminada con éxito")
        self.assertFalse(Task.objects.filter(pk=self.task.pk).exists())