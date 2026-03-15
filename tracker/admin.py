from django.contrib import admin
from .models import JobApplication


@admin.register(JobApplication)
class JobApplicationAdmin(admin.ModelAdmin):
    """Admin panel display settings"""
    #"""Настройка отображения в админке"""
    
    list_display = ['position', 'company', 'status', 'applied_date']
    list_filter = ['status', 'applied_date']
    search_fields = ['company', 'position']
    date_hierarchy = 'applied_date'