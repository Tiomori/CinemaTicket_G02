import json

from django.test import TestCase
from django.urls import reverse

from config import constants
from core.responses import json_response


class SkeletonTests(TestCase):
    def test_home_page_opens_with_group_color(self):
        response = self.client.get(reverse("core:home"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, constants.ACCENT_COLOR)

    def test_default_django_admin_is_disabled(self):
        response = self.client.get("/admin/")
        self.assertEqual(response.status_code, 404)

    def test_json_response_has_fixed_format(self):
        response = json_response(False, "خطا", status=400)
        self.assertEqual(response.status_code, 400)
        self.assertEqual(
            json.loads(response.content),
            {"ok": False, "message": "خطا", "data": None},
        )
