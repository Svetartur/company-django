from django.contrib import admin
from .models import Department, Employee, News, Service, ContactMessage

admin.site.site_header = "Администрирование компании"
admin.site.site_title = "Панель управления"
admin.site.index_title = "Управление данными компании"


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ("name", "manager", "phone", "created_at")
    search_fields = ("name", "manager")


@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ("full_name", "position", "email", "department")
    list_filter = ("department",)
    search_fields = ("full_name", "email")


@admin.register(News)
class NewsAdmin(admin.ModelAdmin):
    list_display = ("title", "author", "published_at", "is_published")
    list_filter = ("is_published",)
    search_fields = ("title",)


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ("name", "price", "duration", "is_available")
    list_filter = ("is_available",)
    search_fields = ("name",)


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "subject", "created_at")
    search_fields = ("name", "email", "subject")
