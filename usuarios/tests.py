from django.test import TestCase, Client
from django.urls import reverse
from usuarios.models import Usuario

class UsuariosTestCase(TestCase):
    def setUp(self):
        self.client = Client()
        self.user_data = {
            'email': 'test@example.com',
            'password': 'testpassword123',
            'debe_cambiar_password': False
        }
        self.user = Usuario.objects.create_user(**self.user_data)

    def test_login_view_status_code(self):
        response = self.client.get(reverse('login'))
        self.assertEqual(response.status_code, 200)

    def test_login_flow(self):
        response = self.client.post(reverse('login'), {
            'username': 'test@example.com', # Django login form uses 'username' field name in HTML even if model is email
            'password': 'testpassword123'
        })
        self.assertEqual(response.status_code, 302)

    def test_registro_view_status_code(self):
        response = self.client.get(reverse('registro'))
        self.assertEqual(response.status_code, 302)

    def test_logout_flow(self):
        self.client.login(email='test@example.com', password='testpassword123')
        response = self.client.post(reverse('logout'))
        self.assertEqual(response.status_code, 302)

    def test_terminos_view(self):
        response = self.client.get(reverse('terminos'))
        self.assertEqual(response.status_code, 200)

    def test_privacidad_view(self):
        response = self.client.get(reverse('privacidad'))
        self.assertEqual(response.status_code, 200)
