from django.shortcuts import redirect
from django.http import JsonResponse
from django.conf import settings
from django.shortcuts import get_object_or_404
from rest_framework.views import APIView
from django.contrib.auth.models import User
from rest_framework.permissions import IsAuthenticated
import stripe
from .models import UserCredits

stripe.api_key = settings.STRIPE_SECRET_KEY
webhook_secret = settings.STRIPE_WEBHOOK_SECRET


# Create your views here.
class CreateCheckoutSession(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        dataDict = dict(request.data)
        success_url = dataDict["success_url"]
        error_url = dataDict["error_url"]
        credits = dataDict["credits"] * 100
        client_id = request.user.id
        try:
            checkout_session = stripe.checkout.Session.create(
                line_items=[
                    {
                        "price_data": {
                            "currency": "usd",
                            "product_data": {
                                "name": "product",
                            },
                            "unit_amount": credits,
                        },
                        "quantity": 1,
                    }
                ],
                client_reference_id=client_id,
                mode="payment",
                success_url=success_url,
                cancel_url=error_url,
                metadata={
                    "success_url": success_url,
                    "error_url": error_url,
                },
            )
            return redirect(checkout_session.url, code=303)
        except Exception as e:
            print(e)
            return e


class WebHook(APIView):
    def post(self, request):
        event = None
        payload = request.body
        sig_header = request.META["HTTP_STRIPE_SIGNATURE"]
        try:
            event = stripe.Webhook.construct_event(payload, sig_header, webhook_secret)
        except ValueError as err:
            # Invalid payload
            raise err
        except stripe.error.SignatureVerificationError as err:
            # Invalid signature
            raise err

        # Handle the event
        if event.type == "checkout.session.completed":
            payment_intent = event.data.object
            payment_status = payment_intent.payment_status
            if payment_status == "failed":
                url = payment_intent.cancel_url
                return redirect(url, code=302)

            credits = payment_intent.amount_total / 100
            user_id = payment_intent.client_reference_id
            user = User.objects.get(id=user_id)
            try:
                user_credits = UserCredits.objects.get(owner=user)
            except UserCredits.DoesNotExist:
                user_credits = UserCredits.objects.create(owner=user, credits=0)
            user_credits = get_object_or_404(UserCredits, owner=user)
            user_credits.credits += credits
            user_credits.save()
            url = payment_intent.success_url
            print("--------payment_intent ---------->", payment_intent)
            return redirect(url, code=302)

        else:
            print("Unhandled event type {}".format(event.type))

        return JsonResponse({"success": True})
