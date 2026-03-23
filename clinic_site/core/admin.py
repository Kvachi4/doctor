from django.contrib import admin
from .models import Service, Doctor, Advice

@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ['title']

@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ['name', 'specialty']

@admin.register(Advice)
class AdviceAdmin(admin.ModelAdmin):
    list_display = ['title', 'created_at']

