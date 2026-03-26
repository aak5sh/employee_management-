from django.shortcuts import render , redirect 
from django.contrib import messages
from .models import employees

# def login(request):
#     return render(request,'index.html')

def get_data(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        age = request.POST.get('age')
        dob = request.POST.get('DOB')
        email = request.POST.get('email')
        emp_id = request.POST.get('emp_id')
        if employees.objects.filter(emp_id=emp_id).exists():
                messages.error(request,'Employee already exists!!')
                return redirect('get_data')
        employee = employees(name=name,age=age,dob=dob,email=email,emp_id=emp_id)    
        employee.save()

        messages.success(request,'employee created successfully')
        return redirect('show_data')
    return render(request,'create.html')
 
def show_data(request):
    employee = employees.objects.all()
    return render(request,'table.html',{'employee':employee})

def delete_data(request,id):
    employees.objects.filter(id=id).delete()
    messages.success(request,'deleted successfully!!')
    return redirect('show_data')

def update_data(request,id):
     employee = employees.objects.get(id=id)
     if request.method == 'POST':
        employee.name = request.POST.get('name')
        employee.age = request.POST.get('age')
        employee.dob = request.POST.get('DOB')
        employee.email = request.POST.get('email')
        employee.emp_id = request.POST.get('emp_id') 
        employee.save()
        messages.success(request,'updated successfully!!!!!')
        return redirect('show_data')
         
     return  render(request,'edit.html',{'employee':employee})     


# Create your views here.















