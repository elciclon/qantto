from django.contrib.auth.admin import UserAdmin
from django.contrib import admin
from django.contrib.auth.models import User
from .models import UserCredits


class UserCreditsInline(admin.StackedInline):
    model = UserCredits
    can_delete = False
    verbose_name_plural = "UserCredits"


class CustomUserAdmin(UserAdmin):
    inlines = (UserCreditsInline,)

    def get_inline_instances(self, request, obj=None):
        if not obj:  # Create view
            return list()
        return super().get_inline_instances(request, obj)


admin.site.unregister(User)
admin.site.register(User, CustomUserAdmin)
