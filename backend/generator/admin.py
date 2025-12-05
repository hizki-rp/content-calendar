"""
Django admin configuration for generator app.
"""
from django.contrib import admin
from .models import ContentRequest, Download


@admin.register(ContentRequest)
class ContentRequestAdmin(admin.ModelAdmin):
    list_display = ('category', 'created_at', 'ip_address')
    list_filter = ('category', 'created_at')
    search_fields = ('category', 'ip_address')
    date_hierarchy = 'created_at'


@admin.register(Download)
class DownloadAdmin(admin.ModelAdmin):
    list_display = ('category', 'format', 'created_at', 'stripe_session_id')
    list_filter = ('category', 'format', 'created_at')
    search_fields = ('category', 'stripe_session_id')
    date_hierarchy = 'created_at'
