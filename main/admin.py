from django.contrib import admin
from .models import Profile, Education, SkillCategory, Skill, Service, Project, Certificate, Contact
# from django.contrib import admin
# from .models import Contact


# Register your models here.
@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'email',
        'subject',
        'created_at'
    )

    search_fields = (
        'name',
        'email',
        'subject'
    )

    list_filter = ('created_at',)



from django.contrib import admin
from .models import Profile, Education, SkillCategory, Skill, Service, Project, Certificate, Contact


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("full_name", "email", "professional_title", "is_active")

    def has_add_permission(self, request):
        return not Profile.objects.exists()


@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    list_display = ("qualification", "institution", "duration", "display_order", "is_active")
    list_editable = ("display_order", "is_active")
    search_fields = ("qualification", "institution")


class SkillInline(admin.TabularInline):
    model = Skill
    extra = 1


@admin.register(SkillCategory)
class SkillCategoryAdmin(admin.ModelAdmin):
    list_display = ("title", "display_order", "is_active")
    list_editable = ("display_order", "is_active")
    inlines = [SkillInline]


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "proficiency", "display_order", "is_active")
    list_filter = ("category", "is_active")
    search_fields = ("name",)


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ("title", "display_order", "is_active")
    list_editable = ("display_order", "is_active")


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "is_featured", "display_order", "is_active")
    list_editable = ("is_featured", "display_order", "is_active")
    list_filter = ("is_featured", "is_active")
    search_fields = ("title", "technologies")


@admin.register(Certificate)
class CertificateAdmin(admin.ModelAdmin):
    list_display = ("title", "issuer", "issue_date", "display_order", "is_active")
    list_editable = ("display_order", "is_active")
    search_fields = ("title", "issuer")


# @admin.register(Contact)
# class ContactAdmin(admin.ModelAdmin):
#     list_display = ("name", "email", "subject", "created_at")
#     search_fields = ("name", "email", "subject")
#     readonly_fields = ("created_at",)
