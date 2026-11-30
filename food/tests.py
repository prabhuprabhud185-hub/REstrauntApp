from django.test import SimpleTestCase


class PageViewTests(SimpleTestCase):
    def test_pages_render(self):
        pages = {
            "/": "index.html",
            "/index.html": "index.html",
            "/menu.html": "menu.html",
            "/administration.html": "administration.html",
            "/contact.html": "contact.html",
        }

        for path, template in pages.items():
            with self.subTest(path=path):
                response = self.client.get(path)

                self.assertEqual(response.status_code, 200)
                self.assertTemplateUsed(response, template)
                self.assertContains(response, 'href="/static/food/style.css"')
