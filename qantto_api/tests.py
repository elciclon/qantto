from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APITestCase

from .urls import *

USERNAME = "testuser"
PASSWORD = "testpassword"
EMAIL = "test@qantto.com"
FIRSTNAME = "tester"
LASTNAME = "automated"


def create_test_user():
    # Creates a test user
    user = User.objects.create_user(username=USERNAME, password=PASSWORD)


class NewUserTest(TestCase):
    def test_new_user(self):
        new_user_url = reverse("user-create")
        response = self.client.post(
            new_user_url,
            {
                "username": USERNAME,
                "password": PASSWORD,
                "email": EMAIL,
                "first_name": FIRSTNAME,
                "last_name": LASTNAME,
            },
        )
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)


class AuthenticationTest(TestCase):
    def setUp(self):
        create_test_user()

    def test_login(self):
        # Obtain JWT token
        token_obtain_url = reverse("token_obtain_pair")
        response = self.client.post(
            token_obtain_url, {"username": USERNAME, "password": PASSWORD}
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)

        self.assertIn("access", response.data)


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


class AnalyticAPITest(APITestCaseBase):
    def test_create_analytic(self):
        self.login()

        data = {
            "resume": [
                {
                    "servicio": "Design-prueba",
                    "subServicio": "Design of landing page-prueba",
                    "pregunta": "prueba",
                    "respuesta": "Más de 7",
                    "precio": "200000",
                }
            ],
            "email": "demo@qantto.io",
        }

        # Create two objects
        response = self.client.post("/api::analityc.analityc/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        response = self.client.post("/api::analityc.analityc/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        response = self.client.post("/api::analityc.analityc/", data, format="json")
        self.assertEqual(
            response.status_code, status.HTTP_201_CREATED
        )  # Use the appropriate status code for successful creation

        # Retrieve the list
        response = self.client.post("/api::analityc.analityc/", data, format="json")
        self.assertEqual(
            response.status_code, status.HTTP_201_CREATED
        )  # Use the appropriate status code for successful creation

        url = reverse("analytic-list")
        response = self.client.get(url, format="json")
        # Assert that the response status code is 200 OK
        self.assertEqual(response.status_code, status.HTTP_200_OK)

        # Retrieve the data from the response
        data = response.json()

        # Extract the ID of the first element from the data
        analytic_id = data["results"][0]["id"]

        # Assert that the response match the data
        self.assertEqual(data["results"][0]["email"], "demo@qantto.io")
        self.assertEqual(
            data["results"][0]["resume"],
            [
                {
                    "servicio": "Design-prueba",
                    "subServicio": "Design of landing page-prueba",
                    "pregunta": "prueba",
                    "respuesta": "Más de 7",
                    "precio": "200000",
                }
            ],
        )

        # Delete the object
        delete_url = reverse("analytic-detail", kwargs={"pk": analytic_id})
        delete_response = self.client.delete(delete_url, format="json")

        # Assert that the response status code is 204 No Content
        self.assertEqual(delete_response.status_code, status.HTTP_204_NO_CONTENT)

        # Retrieve the list again to verify the deletion
        response = self.client.get(url, format="json")

        # Assert that the response status code is 200 OK
        self.assertEqual(response.status_code, status.HTTP_200_OK)

        # Retrieve the data from the response
        data = response.json()
        data = data["results"]

        # Assert that the deleted object no longer exists in the data
        deleted_analytic_ids = [analytic["id"] for analytic in data]
        self.assertNotIn(analytic_id, deleted_analytic_ids)


class LeadAPITest(APITestCaseBase):
    def setUp(self):
        # Creates a test user
        self.username = "testuser"
        self.password = "testpassword"
        self.user = User.objects.create_user(
            username=self.username, password=self.password
        )

    def test_create_lead(self):
        self.login()

        data = {
            "resume": {"something": "value"},
            "email": "demo@qantto.io",
            "name": "develop",
            "tel": "12345678",
        }

        # Create two objects
        response = self.client.post("/api::lead.lead/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        response = self.client.post("/api::lead.lead/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        response = self.client.post("/api::lead.lead/", data, format="json")
        self.assertEqual(
            response.status_code, status.HTTP_201_CREATED
        )  # Use the appropriate status code for successful creation

        # Retrieve the list
        response = self.client.post("/api::lead.lead/", data, format="json")
        self.assertEqual(
            response.status_code, status.HTTP_201_CREATED
        )  # Use the appropriate status code for successful creation

        url = reverse("lead-list")
        response = self.client.get(url, format="json")
        # Assert that the response status code is 200 OK
        self.assertEqual(response.status_code, status.HTTP_200_OK)

        # Retrieve the data from the response
        data = response.json()

        # Extract the ID of the first element from the data
        lead_id = data["results"][0]["id"]

        # Assert that the response match the data
        self.assertEqual(data["results"][0]["email"], "demo@qantto.io")
        self.assertEqual(
            data["results"][0]["resume"],
            {"something": "value"},
        )

        # Delete the object
        delete_url = reverse("lead-detail", kwargs={"pk": lead_id})
        delete_response = self.client.delete(delete_url, format="json")

        # Assert that the response status code is 204 No Content
        self.assertEqual(delete_response.status_code, status.HTTP_204_NO_CONTENT)

        # Retrieve the list again to verify the deletion
        response = self.client.get(url, format="json")

        # Assert that the response status code is 200 OK
        self.assertEqual(response.status_code, status.HTTP_200_OK)

        # Retrieve the data from the response
        data = response.json()
        data = data["results"]

        # Assert that the deleted object no longer exists in the data
        deleted_lead_ids = [lead["id"] for lead in data]
        self.assertNotIn(lead_id, deleted_lead_ids)

    def test_post_lead(self):
        initialLeads = Lead.objects.count()
        # Log in the user
        self.login()
        # Send a POST request to the API endpoint
        url = reverse("lead-list")
        data = {
            "email": "test@test.com",
            "name": "test",
            "tel": "1234567890",
            "resume": '{"name": "test"}',
        }
        response = self.client.post(url, data, format="json")

        # Assert that the response status code is 201 CREATED
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

        self.assertEqual(Lead.objects.count(), initialLeads + 1)


class ServiceAPITest(APITestCaseBase):
    def setUp(self):
        # Creates a test user
        self.username = "testuser"
        self.password = "testpassword"
        self.user = User.objects.create_user(
            username=self.username, password=self.password
        )

    def test_create_service(self):
        self.login()
        data = {"nameService": "test", "identifier": "identifier"}

        # Create two objects
        response = self.client.post("/api::service.service/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        response = self.client.post("/api::service.service/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

        response = self.client.post("/api::service.service/", data, format="json")
        self.assertEqual(
            response.status_code, status.HTTP_201_CREATED
        )  # Use the appropriate status code for successful creation
        response = self.client.post("/api::service.service/", data, format="json")
        self.assertEqual(
            response.status_code, status.HTTP_201_CREATED
        )  # Use the appropriate status code for successful creation

        # Retrieve the list
        url = reverse("service-list")
        response = self.client.get(url, format="json")
        # Assert that the response status code is 200 OK
        self.assertEqual(response.status_code, status.HTTP_200_OK)

        # Retrieve the data from the response
        data = response.json()
        # Extract the ID of the first element from the data
        service_id = data["results"][0]["id"]

        # Assert that the response match the data
        self.assertEqual(data["results"][0]["nameService"], "test")
        self.assertEqual(data["results"][0]["identifier"], "identifier")

        # Delete the object
        delete_url = reverse("service-detail", kwargs={"pk": service_id})
        delete_response = self.client.delete(delete_url, format="json")

        # Assert that the response status code is 204 No Content
        self.assertEqual(delete_response.status_code, status.HTTP_204_NO_CONTENT)

        # Retrieve the list again to verify the deletion
        response = self.client.get(url, format="json")

        # Assert that the response status code is 200 OK
        self.assertEqual(response.status_code, status.HTTP_200_OK)

        # Retrieve the data from the response
        data = response.json()
        data = data["results"]

        # Assert that the deleted subservice no longer exists in the data
        deleted_service_ids = [service["id"] for service in data]
        self.assertNotIn(service_id, deleted_service_ids)


class SubServiceAPITest(APITestCaseBase):
    def setUp(self):
        # Creates a test user
        self.username = "testuser"
        self.password = "testpassword"
        self.user = User.objects.create_user(
            username=self.username, password=self.password
        )

    def test_subservice(self):
        self.login()

        service = Service.objects.create(
            nameService="test", identifier="identifier", owner=self.user
        )
        # Create some SubService objects for testing, store nested sections
        data = {
            "section": [
                {
                    "answers": [
                        {"price": 500, "__temp_key__": 0, "title": "test_response"},
                        {"price": 20, "__temp_key__": 1, "title": "test_response2"},
                        {"price": 0, "__temp_key__": 2},
                    ],
                    "__temp_key__": 0,
                    "question": "test",
                },
                {
                    "answers": [
                        {"price": 70, "__temp_key__": 0, "title": "response3"},
                        {"price": 0, "__temp_key__": 1},
                    ],
                    "__temp_key__": 1,
                    "question": "test2",
                },
            ],
            "services": {
                "disconnect": [],
                "connect": [{"id": service.id, "position": {"end": True}}],
            },
            "name": "develop",
        }

        # Create two objects
        response = self.client.post(
            "/api::sub-service.sub-service/", data, format="json"
        )
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        response = self.client.post(
            "/api::sub-service.sub-service/", data, format="json"
        )
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

        # Retrieve the list
        url = reverse("subservice-list")
        response = self.client.get(url, format="json")

        # Assert that the response status code is 200 OK
        self.assertEqual(response.status_code, status.HTTP_200_OK)

        # Retrieve the data from the response
        data = response.json()

        # Extract the ID of the first element from the data
        subservice_id = data["results"][0]["id"]

        # Delete the subservice
        delete_url = reverse("subservice-detail", kwargs={"pk": subservice_id})
        delete_response = self.client.delete(delete_url, format="json")

        # Assert that the response status code is 204 No Content
        self.assertEqual(delete_response.status_code, status.HTTP_204_NO_CONTENT)

        # Retrieve the subservices list again to verify the deletion
        response = self.client.get(url, format="json")

        # Assert that the response status code is 200 OK
        self.assertEqual(response.status_code, status.HTTP_200_OK)

        # Retrieve the data from the response
        data = response.json()
        data = data["results"]

        # Assert that the deleted subservice no longer exists in the data
        deleted_subservice_ids = [subservice["id"] for subservice in data]
        self.assertNotIn(subservice_id, deleted_subservice_ids)


class WelcomeAPITest(APITestCaseBase):
    def setUp(self):
        # Creates a test user
        self.username = "testuser"
        self.password = "testpassword"
        self.user = User.objects.create_user(
            username=self.username, password=self.password
        )

    def test_create_welcome(self):
        tokens = self.get_tokens()
        access_token = tokens["access"]

        # Set the token in the client's Authorization header
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {access_token}")
        data = {
            "title": "prueba2",
            "description": "Recibe una cotización",
        }
        # Create one object
        response = self.client.post(
            "/api::welcome-page.welcome-page/", data, format="json"
        )
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

        # Retrieve the data
        url = reverse("welcome-list")
        response = self.client.get(url, format="json")
        # Retrieve the data from the response
        data = response.json()
        # Assert that the response match the data
        self.assertEqual(data[0]["title"], "prueba2")
        self.assertEqual(data[0]["description"], "Recibe una cotización")
        # Modify data
        data[0]["title"] = "prueba3"
        response = self.client.put(
            "/api::welcome-page.welcome-page/1", data, format="json"
        )
        # Assert that the response match the data
        self.assertEqual(data[0]["title"], "prueba3")
        self.assertEqual(data[0]["description"], "Recibe una cotización")
