from django.contrib import admin
from .models import Job

@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display = ("title", "company_name", "location", "employment_type", "is_active", "created_at")
    list_filter = ("is_active", "employment_type", "experience_level", "location")
    search_fields = ("title", "company_name", "description", "skills")
    date_hierarchy = "created_at"
