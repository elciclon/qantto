from django.contrib import admin
from social_django.models import Association, Nonce, UserSocialAuth
import nested_admin

# Register your models here.
from .models import Service, SubService, Section, Answer, Analytic, Lead


class OnlyOwnObjects(object):
    def get_queryset(self, request):
        qs = super(OnlyOwnObjects, self).get_queryset(request)
        if request.user.is_superuser:
            return qs
        return qs.filter(owner=request.user)


class AdminWithOwner(nested_admin.NestedModelAdmin):
    def save_model(self, request, obj, form, change):
        if getattr(obj, "owner", None) is None:
            obj.owner = request.user
        if hasattr(obj, "createdBy") and (not obj.createdBy):
            obj.createdBy = request.user
        if hasattr(obj, "updatedBy"):
            obj.updatedBy = request.user

        obj.save()


class AnswerInLine(nested_admin.NestedStackedInline):
    model = Answer
    extra = 1
    fields = ["title", "price"]


class SectionInLine(nested_admin.NestedStackedInline):
    model = Section
    extra = 1
    fields = ["question"]
    inlines = [AnswerInLine]


class SubServiceInline(nested_admin.NestedStackedInline):
    model = SubService
    extra = 1
    fields = ["name", "createdBy", "updatedBy"]
    inlines = [SectionInLine]


class ServiceAdmin(AdminWithOwner, OnlyOwnObjects):
    fields = [
        "nameService",
        "tel",
        "identifier",
        "image",
        "createdBy",
        "updatedBy",
    ]
    readonly_fields = ["createdBy", "updatedBy"]
    inlines = [SubServiceInline]


class LeadAdmin(AdminWithOwner, OnlyOwnObjects):
    fields = ["email", "name", "tel", "createdBy", "updatedBy", "resume"]
    readonly_fields = ["createdBy", "updatedBy", "resume"]


class AnalyticAdmin(AdminWithOwner, OnlyOwnObjects):
    fields = ["email", "createdBy", "updatedBy", "resume"]
    readonly_fields = ["createdBy", "updatedBy", "resume"]


admin.site.register(Lead, LeadAdmin)
admin.site.register(Analytic, AnalyticAdmin)
admin.site.register(Service, ServiceAdmin)
admin.site.unregister(Association)
admin.site.unregister(Nonce)
admin.site.unregister(UserSocialAuth)
