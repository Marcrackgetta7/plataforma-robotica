from django.test import TestCase, Client
from django.urls import reverse
from usuarios.models import Usuario

class CronogramaTestCase(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = Usuario.objects.create_user(
            email='test@example.com',
            password='testpassword',
            debe_cambiar_password=False
        )

    def test_lista_actividades_view(self):
        self.client.login(email='test@example.com', password='testpassword')
        response = self.client.get(reverse('lista_actividades'))
        self.assertIn(response.status_code, [200, 302])

    def test_crear_actividad_view_non_admin(self):
        self.client.login(email='test@example.com', password='testpassword')
        response = self.client.get(reverse('crear_actividad'))
        self.assertEqual(response.status_code, 403)
