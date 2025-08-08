from django.contrib import admin
from .models import Form

class FormAdmin(admin.ModelAdmin):
    list_display = ('last_name', 'first_name', 'start_date', "current_occupation", "email")
    search_fields = ('first_name', 'last_name')
    list_filter = ('start_date', 'current_occupation')
    ordering = ('last_name', 'first_name')


# Register your models here.
admin.site.register(Form, FormAdmin)