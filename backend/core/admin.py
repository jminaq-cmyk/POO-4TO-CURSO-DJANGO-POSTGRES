from django.contrib import admin
from .models import Note, MenuItem


@admin.register(Note)
class NoteAdmin(admin.ModelAdmin):
    list_display = ["title", "owner", "created_at", "is_active"]
    search_fields = ["title", "owner__email"]
    list_filter = ["is_active", "created_at"]


@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):
    list_display = ["name", "parent", "order", "url_name", "is_active"]
    list_filter = ["is_active", "parent"]
    search_fields = ["name", "url_name"]
    ordering = ["order", "name"]