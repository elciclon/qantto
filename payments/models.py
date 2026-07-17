from django.db import models


# Create your models here.
class UserCredits(models.Model):
    owner = models.OneToOneField("auth.User", on_delete=models.CASCADE)
    credits = models.PositiveIntegerField()
