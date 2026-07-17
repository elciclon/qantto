from django.contrib.auth.models import User


def create_user(strategy, details, backend, user=None, *args, **kwargs):
    if user:
        return {'is_new': False}

    email = details['email']
    if User.objects.filter(email=email).exists():
        return {'is_new': False}
    else:
        return {
            'is_new': True,
            'user': User.objects.create_user(email=email, username=email)
        }
