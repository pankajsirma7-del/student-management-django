from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .forms import StudentForm
from .models import Student


class StudentTests(TestCase):
    def setUp(self):
        self.data = {'name': 'Asha', 'email': 'asha@example.com',
                     'roll_no': '101', 'course': 'CSE', 'year': 2022}
        Student.objects.create(**self.data)

    def test_logged_out_user_is_redirected(self):
        response = self.client.get(reverse('student_list'))
        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse('login'), response.url)

    def test_search_by_name(self):
        self.client.force_login(User.objects.create_user('tester'))
        response = self.client.get(reverse('student_list'), {'q': 'ash'})
        self.assertContains(response, 'Asha')

    def test_duplicate_roll_number_is_rejected(self):
        form = StudentForm(data={**self.data, 'email': 'new@example.com'})
        self.assertFalse(form.is_valid())
        self.assertIn('roll_no', form.errors)