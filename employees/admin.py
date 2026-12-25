from django.contrib import admin

from employees.models import Department, Employee


class EmployeeAdmin(admin.ModelAdmin):
    list_display = ('id', 'full_name', 'email', 'designation', 'department', 'salary','is_active')
    list_filter = ('department', 'designation')
    search_fields = ('first_name', 'last_name', 'designation')
    list_editable = ('designation', 'is_active')
    list_display_links = ('full_name', 'email')
    ordering = ['id']

# Register your models here.
admin.site.register(Department)
admin.site.register(Employee, EmployeeAdmin)
