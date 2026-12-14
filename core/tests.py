from django.test import TestCase, Client
from django.urls import reverse
from usuarios.models import Usuario

class CoreViewsTestCase(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = Usuario.objects.create_user(
            email='test@example.com',
            password='testpassword',
            debe_cambiar_password=False
        )
        self.admin_user = Usuario.objects.create_superuser(
            email='admin@example.com',
            password='adminpassword',
            debe_cambiar_password=False
        )

    def test_portal_view(self):
        response = self.client.get(reverse('portal'))
        self.assertEqual(response.status_code, 200)

    def test_dashboard_view_unauthenticated(self):
        response = self.client.get(reverse('dashboard'))
        self.assertNotEqual(response.status_code, 200)

    def test_dashboard_view_authenticated_non_admin(self):
        self.client.login(email='test@example.com', password='testpassword')
        response = self.client.get(reverse('dashboard'))
        self.assertEqual(response.status_code, 302) # Redirects to portal

    def test_dashboard_view_authenticated_admin(self):
        self.client.login(email='admin@example.com', password='adminpassword')
        response = self.client.get(reverse('dashboard'))
        self.assertEqual(response.status_code, 200)

    def test_editar_portal_unauthenticated(self):
        response = self.client.get(reverse('editar_portal'))
        self.assertNotEqual(response.status_code, 200)

    def test_crear_logro_view_unauthenticated(self):
        response = self.client.get(reverse('crear_logro'))
        self.assertNotEqual(response.status_code, 200)
