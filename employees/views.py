from urllib import request

from django.shortcuts import redirect, render,get_object_or_404
from .models import Employee
from .forms import EmployeeForm
from django.contrib.auth.decorators import login_required ,permission_required


# Create your views here.

# decided which url pattern to create
# Created URL pattern in the main urls.py and forward it to employees.urls
# created the view
#Created the template to display the  details

def employee_detail(request, id):
    employee = get_object_or_404(Employee, id=id)
    context = {
        'employee': employee
    }
    return render(request, 'employee_detail.html', context)

@login_required 
@permission_required('employees.add_employee', raise_exception=True)
def add_employee(request):
    if request.method == 'POST':
        form = EmployeeForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            # Redirect to a success page or the employee detail page
            return redirect('employee_detail', id=form.instance.id)
        else:
            print(form.errors)  # Print form errors for debugging
    else:
        form = EmployeeForm()
    context = {
        'form': form
    }

    return render(request, 'add_employee.html', context)

@login_required
@permission_required('employees.change_employee', raise_exception=True)
def edit_employee(request, id):
    employee = get_object_or_404(Employee, id=id)
    if request.method == 'POST':
        form = EmployeeForm(request.POST, request.FILES, instance=employee)
        if form.is_valid():
            form.save()
            return redirect('employee_detail', id=employee.id)
    else:
        form = EmployeeForm(instance=employee)
    context = {
        'form': form,
        'employee': employee
    }
    return render(request, 'edit_employee.html', context)
@login_required
@permission_required('employees.delete_employee', raise_exception=True)
def delete_employee(request, id):
    employee = get_object_or_404(Employee, id=id)
    if request.method == 'POST':
        employee.delete()
        return redirect('home')  # Redirect to the home page after deletion
    context = {
        'employee': employee
    }
    return render(request, 'delete_employee.html', context)
