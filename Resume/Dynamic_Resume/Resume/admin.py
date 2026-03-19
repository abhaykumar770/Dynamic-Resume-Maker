from django.contrib import admin
from .models import ResumeEntry, ActivityLog

@admin.register(ResumeEntry)
class ResumeAdmin(admin.ModelAdmin):
    list_display = ('resume_id', 'name', 'email', 'created_at', 'download_count')
    search_fields = ('resume_id', 'name', 'email')
    readonly_fields = ('resume_id', 'created_at')

@admin.register(ActivityLog)
class ActivityLogAdmin(admin.ModelAdmin):
    list_display = ('resume_id', 'action', 'method', 'recipient', 'timestamp')
    list_filter = ('action', 'method', 'timestamp')
    search_fields = ('resume_id', 'recipient')