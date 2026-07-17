from django.core.exceptions import ValidationError
from django.core.validators import validate_email
from django.db import models
from django.utils.translation import gettext as _


class ModelWithImage(models.Model):
    image = models.ImageField(
        upload_to="uploads/images",
        null=True,
        blank=True,
        width_field="image_width",
        height_field="image_height",
    )
    image_width = models.PositiveIntegerField(null=True, blank=True, editable=False)
    image_height = models.PositiveIntegerField(null=True, blank=True, editable=False)

    class Meta:
        abstract = True


class ModelWithOwner(models.Model):
    def save(self, *args, **kwargs):
        self.owner = self.parent().owner
        super(ModelWithOwner, self).save(*args, **kwargs)

    owner = models.ForeignKey("auth.User", on_delete=models.CASCADE)

    def parent(self):
        raise NotImplementedError(
            "parent() must be implemented by a subclass (from {})".format(
                self.__class__.__name__
            )
        )

    class Meta:
        abstract = True


class ModelWithOwnerExplicit(ModelWithOwner):
    def save(self, *args, owner=None, **kwargs):
        if owner:
            self.owner = owner
        if id and (not owner and not self.owner):
            raise ValueError(
                "owner is required when creating an instance of {}".format(
                    self.__class__.__name__
                )
            )
        super(ModelWithOwner, self).save(*args, **kwargs)

    class Meta:
        abstract = True


class Analytic(ModelWithOwnerExplicit):
    email = models.EmailField(max_length=100, validators=[validate_email])
    # Fields named in the Java syntax style since that's what the database returns.
    createdAt = models.DateTimeField(auto_now_add=True)
    updatedAt = models.DateTimeField(auto_now=True)
    publishedAt = models.DateTimeField(auto_now_add=True)
    resume = models.JSONField(blank=True, null=True)

    # Relations to the user
    createdBy = models.ForeignKey(
        "auth.User",
        related_name="analytic_created",
        on_delete=models.CASCADE,
        null=True,
    )
    updatedBy = models.ForeignKey(
        "auth.User",
        related_name="analytic_updated",
        on_delete=models.CASCADE,
        null=True,
    )

    class Meta:
        ordering = ["createdAt"]

    def __str__(self):
        return self.email or ""


class Lead(ModelWithOwnerExplicit):
    email = models.EmailField(max_length=100, validators=[validate_email])
    name = models.CharField(max_length=100, null=True)
    tel = models.CharField(max_length=20, null=True, verbose_name=_("Telephone"))
    # Fields named in the Java syntax style since that's what the database returns.
    createdAt = models.DateTimeField(auto_now_add=True)
    updatedAt = models.DateTimeField(auto_now=True)
    publishedAt = models.DateTimeField(auto_now_add=True)
    resume = models.JSONField(blank=True, null=True)

    # Relations to the user
    createdBy = models.ForeignKey(
        "auth.User",
        related_name="lead_created",
        on_delete=models.CASCADE,
        null=True,
    )
    updatedBy = models.ForeignKey(
        "auth.User",
        related_name="lead_updated",
        on_delete=models.CASCADE,
        null=True,
    )

    class Meta:
        ordering = ["createdAt"]

    def __str__(self):
        return self.email or ""


class Service(ModelWithOwnerExplicit, ModelWithImage):
    # Fields named in the Java syntax style since that's what the database returns.
    nameService = models.CharField(
        max_length=100, null=True, verbose_name=_("Service Name")
    )
    tel = models.CharField(max_length=20, null=True, verbose_name=_("Telephone"))
    identifier = models.CharField(max_length=100, null=True)
    createdAt = models.DateTimeField(auto_now_add=True)
    updatedAt = models.DateTimeField(auto_now=True)
    publishedAt = models.DateTimeField(auto_now_add=True)
    resume = models.JSONField(null=True)
    # Relations to the user
    createdBy = models.ForeignKey(
        "auth.User",
        related_name="service_created",
        on_delete=models.CASCADE,
        null=True,
    )
    updatedBy = models.ForeignKey(
        "auth.User",
        related_name="service_updated",
        on_delete=models.CASCADE,
        null=True,
    )

    class Meta:
        ordering = ["createdAt"]

    def __str__(self):
        return self.nameService or ""


class SubService(ModelWithOwner, ModelWithImage):
    # Fields named in the Java syntax style since that's what the database returns.
    name = models.CharField(max_length=100, null=True)
    createdAt = models.DateTimeField(auto_now_add=True)
    updatedAt = models.DateTimeField(auto_now=True)
    publishedAt = models.DateTimeField(auto_now_add=True)
    # Relations to Service
    services = models.ForeignKey(
        Service, on_delete=models.CASCADE, null=True, related_name="sub_service"
    )

    # Relations to the user
    createdBy = models.ForeignKey(
        "auth.User",
        related_name="sub_service_created",
        on_delete=models.CASCADE,
        null=True,
    )
    updatedBy = models.ForeignKey(
        "auth.User",
        related_name="sub_service_updated",
        on_delete=models.CASCADE,
        null=True,
    )

    class Meta:
        ordering = ["createdAt"]

    def parent(self):
        return self.services

    def __str__(self):
        return self.name or ""


class Section(ModelWithOwner):
    question = models.CharField(max_length=100, null=True)
    sub_service = models.ForeignKey(
        SubService, on_delete=models.CASCADE, null=True, related_name="section"
    )

    def parent(self):
        return self.sub_service

    def __str__(self):
        return self.question or ""


class Answer(ModelWithOwner, ModelWithImage):
    title = models.CharField(max_length=100, null=True)
    price = models.FloatField(null=True)
    section = models.ForeignKey(
        Section, on_delete=models.CASCADE, null=True, related_name="answers"
    )

    def parent(self):
        return self.section

    def __str__(self):
        return self.title or ""


class Welcome(ModelWithOwnerExplicit, ModelWithImage):
    title = models.CharField(max_length=100)
    description = models.CharField(max_length=500)
    # Fields named in the Java syntax style since that's what the database returns.
    createdAt = models.DateTimeField(auto_now_add=True)
    updatedAt = models.DateTimeField(auto_now=True)
    publishedAt = models.DateTimeField(auto_now_add=True)
    # Relations to the user
    createdBy = models.ForeignKey(
        "auth.User",
        related_name="welcome_created",
        on_delete=models.CASCADE,
        null=True,
    )
    updatedBy = models.ForeignKey(
        "auth.User",
        related_name="welcome_updated",
        on_delete=models.CASCADE,
        null=True,
    )

    class Meta:
        ordering = ["createdAt"]

    def save(self, *args, **kwargs):
        if not self.pk:
            if Welcome.objects.filter(owner=self.owner).exists():
                raise ValidationError(
                    "Ya existe una instancia de Welcome para este usuario."
                )
        else:
            # Si es una actualización, permitir guardar la instancia sin realizar la validación
            super().save(*args, **kwargs)
            return

        # Guardar la instancia de Welcome
        super().save(*args, **kwargs)
