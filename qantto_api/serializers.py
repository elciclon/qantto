from django.contrib.auth.models import User
from rest_framework import serializers
from qantto_api.models import *
from django.contrib.auth import authenticate


class SerializerBase(object):
    def add_image(self, instance, representation):
        if instance.image:
            image_to_representation = {
                "id": instance.image,
                "width": instance.image_width,
                "height": instance.image_height,
            }
            representation["image"] = image_to_representation


class UserLoginSerializer(serializers.Serializer):
    """
    Serializer class to authenticate users with username and password.
    """

    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Incorrect Credentials")


class UserSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = User
        fields = ["id", "first_name", "last_name", "username", "email", "password"]

    def to_representation(self, instance):
        data = super().to_representation(instance)
        data.pop("password", None)
        return data

    def create(self, validated_data):
        password = validated_data.pop("password", None)
        user = User(**validated_data)
        if password is not None:
            user.set_password(password)
        user.save()
        return user


class ServiceSerializer(serializers.HyperlinkedModelSerializer, SerializerBase):
    createdBy = serializers.SerializerMethodField()
    updatedBy = serializers.SerializerMethodField()

    class Meta:
        model = Service
        fields = [
            "id",
            "nameService",
            "identifier",
            "createdAt",
            "updatedAt",
            "publishedAt",
            "image",
            "createdBy",
            "updatedBy",
        ]

    def to_representation(self, instance):
        representation = super().to_representation(instance)
        representation["id"] = instance.id
        self.add_image(instance, representation)
        return representation

    def get_createdBy(self, instance):
        user = instance.createdBy
        serializer = UserSerializer(user)
        return serializer.data

    def get_updatedBy(self, instance):
        user = instance.updatedBy
        serializer = UserSerializer(user)
        return serializer.data


class AnswerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Answer
        fields = ["id", "title", "price", "image"]


class SectionSerializer(serializers.HyperlinkedModelSerializer):
    answers = AnswerSerializer(many=True)

    class Meta:
        model = Section
        fields = ["id", "question", "answers"]


class SubServiceSerializer(serializers.HyperlinkedModelSerializer, SerializerBase):
    createdBy = serializers.SerializerMethodField()
    updatedBy = serializers.SerializerMethodField()
    section = SectionSerializer(many=True)
    services = serializers.JSONField()

    class Meta:
        model = SubService
        fields = [
            "id",
            "name",
            "createdAt",
            "updatedAt",
            "publishedAt",
            "image",
            "section",
            "services",
            "createdBy",
            "updatedBy",
        ]

    def to_representation(self, instance):
        representation = super().to_representation(instance)
        representation["id"] = instance.id
        self.add_image(instance, representation)
        # Retrieve sections for the instance and include them in the response
        sections = instance.section.all()
        section_data = SectionSerializer(sections, many=True).data
        representation["section"] = section_data
        services_list = [instance.services]
        services = {"count": len(services_list)}
        representation["services"] = services

        return representation

    def get_createdBy(self, instance):
        user = instance.createdBy
        serializer = UserSerializer(user)
        return serializer.data

    def get_updatedBy(self, instance):
        user = instance.updatedBy
        serializer = UserSerializer(user)
        return serializer.data

    def create(self, validated_data):
        sections_data = validated_data.pop("section")
        services = validated_data.pop("services")
        service_id = services["connect"][0]["id"]
        parent_service = Service.objects.get(id=service_id)
        subservice = SubService.objects.create(
            **validated_data, services=parent_service
        )
        for section_data in sections_data:
            answers_data = section_data.pop("answers")
            section = Section.objects.create(sub_service=subservice, **section_data)
            for answer_data in answers_data:
                answer = Answer.objects.create(section=section, **answer_data)
        subservice.save()

        return subservice


class AnalyticSerializer(serializers.HyperlinkedModelSerializer):
    owner = serializers.ReadOnlyField(source="owner.username")
    createdBy = serializers.SerializerMethodField()
    updatedBy = serializers.SerializerMethodField()
    resume = serializers.JSONField()

    class Meta:
        model = Analytic
        fields = [
            "id",
            "email",
            "createdAt",
            "updatedAt",
            "publishedAt",
            "resume",
            "owner",
            "createdBy",
            "updatedBy",
        ]

    def to_representation(self, instance):
        representation = super().to_representation(instance)
        representation["id"] = instance.id
        return representation

    def get_createdBy(self, instance):
        user = instance.createdBy
        serializer = UserSerializer(user)
        return serializer.data

    def get_updatedBy(self, instance):
        user = instance.updatedBy
        serializer = UserSerializer(user)
        return serializer.data


class LeadSerializer(serializers.HyperlinkedModelSerializer):
    owner = serializers.ReadOnlyField(source="owner.username")
    createdBy = serializers.SerializerMethodField()
    updatedBy = serializers.SerializerMethodField()
    resume = serializers.JSONField()

    class Meta:
        model = Lead
        fields = [
            "id",
            "email",
            "name",
            "tel",
            "resume",
            "createdAt",
            "updatedAt",
            "publishedAt",
            "owner",
            "createdBy",
            "updatedBy",
        ]

    def to_representation(self, instance):
        representation = super().to_representation(instance)
        representation["id"] = instance.id
        return representation

    def get_createdBy(self, instance):
        user = instance.createdBy
        serializer = UserSerializer(user)
        return serializer.data

    def get_updatedBy(self, instance):
        user = instance.updatedBy
        serializer = UserSerializer(user)
        return serializer.data


class WelcomeSerializer(serializers.HyperlinkedModelSerializer):
    createdBy = serializers.SerializerMethodField()
    updatedBy = serializers.SerializerMethodField()

    class Meta:
        model = Welcome
        fields = [
            "id",
            "title",
            "description",
            "createdAt",
            "updatedAt",
            "publishedAt",
            "image",
            "createdBy",
            "updatedBy",
        ]

    def to_representation(self, instance):
        representation = super().to_representation(instance)
        representation["id"] = instance.id
        return representation

    def get_createdBy(self, instance):
        user = instance.createdBy
        serializer = UserSerializer(user)
        return serializer.data

    def get_updatedBy(self, instance):
        user = instance.updatedBy
        serializer = UserSerializer(user)
        return serializer.data
