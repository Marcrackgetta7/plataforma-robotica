from django.test import TestCase, Client
from django.urls import reverse
from usuarios.models import Usuario

class InventarioTestCase(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = Usuario.objects.create_user(
            email='test@example.com',
            password='testpassword',
            debe_cambiar_password=False
        )

    def test_lista_componentes_view(self):
        self.client.login(email='test@example.com', password='testpassword')
        response = self.client.get(reverse('lista_componentes'))
        self.assertIn(response.status_code, [200, 302])

    def test_registrar_movimiento_view(self):
        self.client.login(email='test@example.com', password='testpassword')
        response = self.client.get(reverse('registrar_movimiento'))
        self.assertIn(response.status_code, [200, 302])
