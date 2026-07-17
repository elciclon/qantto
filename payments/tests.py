from types import SimpleNamespace
from unittest import mock

from django.urls import reverse
from rest_framework.test import APITestCase
from django.contrib.auth.models import User
from rest_framework import status
from .models import UserCredits


from .urls import *

USERNAME = "testuser"
PASSWORD = "testpassword"


def create_test_user():
    # Creates a test user
    user = User.objects.create_user(username=USERNAME, password=PASSWORD)


class APITestCaseBase(APITestCase):
    def setUp(self):
        create_test_user()

    def get_tokens(self):
        token_obtain_url = reverse("token_obtain_pair")
        response = self.client.post(
            token_obtain_url, {"username": USERNAME, "password": PASSWORD}
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        return response.data

    def login(self):
        tokens = self.get_tokens()
        access_token = tokens["access"]

        # Set the token in the client's Authorization header
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {access_token}")


class CheckoutAPITest(APITestCaseBase):
    def test_checkout(self):
        self.login()

        data = {
            "success_url": "http://localhost:8000/",
            "error_url": "http://localhost:8000/",
            "credits": 5,
        }

        response = self.client.post("/payments/start/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_302_FOUND)


class StripeResponseMock(object):
    type = "checkout.session.completed"
    data = SimpleNamespace(
        **{
            "object": SimpleNamespace(
                **{
                    "amount_total": 500,
                    "success_url": "https://localhost/8000",
                    "cancel_url": "https://localhost/8000",
                    "client_reference_id": 1,
                    "payment_status": "paid",
                }
            )
        }
    )


class WebHookAPITest(APITestCaseBase):
    def pay_credits(self, data, headers):
        response = self.client.post(
            "/payments/complete/", data, format="json", headers=headers
        )
        return response

    @mock.patch("stripe.Webhook.construct_event", return_value=StripeResponseMock())
    def test_webhook(self, retrieve_mock):
        self.login()
        headers = {"STRIPE_SIGNATURE": "dummy"}
        data = {
            "amount_total": 500,
            "success_url": "https://localhost/8000",
            "cancel_url": "https://localhost/8000",
            "client_reference_id": 1,
            "payment_status": "paid",
        }

        response = self.pay_credits(data, headers)
        self.assertEqual(response.status_code, status.HTTP_302_FOUND)
        user = User.objects.get(id=1)
        user_credits = UserCredits.objects.get(owner=user)
        credits = user_credits.credits
        self.assertEqual(credits, 5)
        # Add more credits
        response = self.pay_credits(data, headers)
        self.assertEqual(response.status_code, status.HTTP_302_FOUND)
        user_credits = UserCredits.objects.get(owner=user)
        credits = user_credits.credits
        self.assertEqual(credits, 10)
