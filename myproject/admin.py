from django.contrib import admin
from .models import Registration

# admin.site.register(Registration)
@admin.register(Registration)
class registrationAdmin(admin.ModelAdmin):
    list_display=('username','email')

