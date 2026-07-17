from django.contrib.auth.models import User
from rest_framework import serializers
from .models import UserCredits


class UserSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = User
        fields = [
            "id",
            "first_name",
            "last_name",
            "username",
        ]


class UserCreditsSerializer(serializers.ModelSerializer):
    owner = serializers.PrimaryKeyRelatedField(queryset=User.objects.all())

    class Meta:
        model = UserCredits
        fields = ["owner"]

    def create(self, validated_data):
        owner_data = validated_data.pop("owner")
        user_credits = UserCredits.objects.create(**validated_data)
        user_credits.owner = owner_data
        user_credits.save()
        return user_credits
