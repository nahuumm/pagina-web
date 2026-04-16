from django.test import SimpleTestCase

class PaginasTests(SimpleTestCase):

    def test_pagina_inicio_status_code(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)

    def test_pagina_acerca_de_status_code(self):
        response = self.client.get('/acerca de/')
        self.assertEqual(response.status_code, 200)

    def test_pagina_inicio_template(self):
        response = self.client.get('/')
        self.assertTemplateUsed(response, 'pagina de inicio.html')

    def test_pagina_acerca_de_template(self):
        response = self.client.get('/acerca de/')
        self.assertTemplateUsed(response, 'acerca de.html')