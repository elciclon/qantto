from django.core.management.base import BaseCommand
from django.conf import settings

import stripe
from django.urls import reverse

# Set your secret key. Remember to switch to your live secret key in production.


class Command(BaseCommand):
    def handle(self, *args, **options):
        stripe.api_key = settings.STRIPE_SECRET_KEY
        domain = "qantt-publi-1uimm2d8pd4nz-1824717253.us-east-2.elb.amazonaws.com/"
        webhook_url = "http://{domain}{url}".format(
            domain=domain, url=reverse("complete")
        )
        print(webhook_url)
        endpoint = stripe.WebhookEndpoint.create(
            url=webhook_url,
            enabled_events=[
                "charge.failed",
                "charge.succeeded",
            ],
        )
        self.stdout.write(self.style.SUCCESS("¡Success!"))
