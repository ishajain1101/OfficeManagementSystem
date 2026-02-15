from django.contrib import admin
from .models import Employee

@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = (
        'empid', 'name', 'desg', 'email',
        'doj'
    )

# Register your models here.
