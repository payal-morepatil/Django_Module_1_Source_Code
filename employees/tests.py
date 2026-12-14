from django.test import SimpleTestCase

class EmployeeViewsTests(SimpleTestCase):
    def test_text_pages(self):
        for url, message in [
            ('/', 'Welcome to Employee Management System'),
            ('/about/', 'This application is developed using Django'),
            ('/contact/', 'Contact Tech Amplifiers'),
        ]:
            with self.subTest(url=url):
                response = self.client.get(url)
                self.assertContains(response, message)

    def test_employee_json(self):
        response = self.client.get('/employee/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {
            'id': 101, 'name': 'Rahul', 'department': 'IT', 'salary': 50000,
        })

    def test_missing_page(self):
        self.assertEqual(self.client.get('/invalid/').status_code, 404)
