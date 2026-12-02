from unittest import mock

from django.test import TestCase

from . import services


class DashboardErrorPageTests(TestCase):
    def test_configured_game_still_renders_dashboard(self):
        response = self.client.get('/juego/melate-retro/')

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'loteria/dashboard.html')

    def test_unknown_game_returns_friendly_404(self):
        response = self.client.get('/juego/inexistente/')

        self.assertEqual(response.status_code, 404)
        self.assertTemplateUsed(response, 'loteria/error.html')
        self.assertContains(response, 'no existe', status_code=404)

    @mock.patch('loteria.views.services.cargar_datos')
    def test_missing_csv_returns_friendly_503(self, cargar_datos):
        cargar_datos.return_value = (None, services.JUEGOS['melate'])

        response = self.client.get('/juego/melate/')

        self.assertEqual(response.status_code, 503)
        self.assertTemplateUsed(response, 'loteria/error.html')
        self.assertContains(response, 'No hay datos', status_code=503)
