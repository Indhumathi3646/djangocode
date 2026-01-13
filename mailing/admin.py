from django.contrib import admin
from .models import formdata

# Register your models here.

@admin.register(formdata)
class formdatas(admin.ModelAdmin):
    list_display=('name','age','published','date')
