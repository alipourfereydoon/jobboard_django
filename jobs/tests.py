from django.test import TestCase
from django.urls import reverse
from .models import Job

class JobTests(TestCase):
    def setUp(self):
        self.job = Job.objects.create(title="Python Developer", company_name="نمونه", location="تهران", description="Build apps", skills="Python, Django")
    def test_string_and_absolute_url(self):
        self.assertIn("Python Developer", str(self.job))
        self.assertEqual(self.job.get_absolute_url(), reverse("jobs:detail", args=[self.job.pk]))
    def test_home_and_detail(self):
        self.assertEqual(self.client.get(reverse("jobs:home")).status_code, 200)
        self.assertEqual(self.client.get(self.job.get_absolute_url()).status_code, 200)
    def test_search_by_keyword(self):
        response = self.client.get(reverse("jobs:list"), {"q": "Python"})
        self.assertContains(response, "Python Developer")
        self.assertEqual(response.context["page_obj"].paginator.count, 1)
    def test_search_excludes_nonmatching_job(self):
        response = self.client.get(reverse("jobs:list"), {"q": "accountant"})
        self.assertEqual(response.context["page_obj"].paginator.count, 0)
