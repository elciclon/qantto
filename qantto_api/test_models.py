import requests as requests
import shutil
from django.test import TestCase
from django.core.files.uploadedfile import SimpleUploadedFile
from qantto_api.models import Service
from django.contrib.auth.models import User


class TestImage(TestCase):
    def test_save(self):
        url = "https://placehold.co/2.png"
        image = SimpleUploadedFile(
            "test.png", content_type="image/jpeg", content=requests.get(url).content
        )
        obj = Service(
            nameService="test",
            identifier="test",
            image=image,
            owner=User.objects.create_user("test", "test"),
        )
        obj.save()

        self.assertEqual(obj.image_width, 20)
        self.assertEqual(obj.image_height, 20)
