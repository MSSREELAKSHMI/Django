from django.shortcuts import render, redirect

from student.forms import StudentForm
from student.models import Student


# Create your views here.
def index(request):
    return render(request,'index.html')
def student_create(request):
    form = StudentForm()
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            age = form.cleaned_data['age']
            print(age)
            if age<=17:
                form.add_error('age',"Age must be greater than  17")
            else:
                form.save()
                return redirect('index')
    return render(request,'student_create.html',{'form':form})
def student_view(request):
    data=Student.objects.all()
    return render(request,'student_view.html',{'data':data})
def student_update(request,id):
    data=Student.objects.get(id=id)
    if request.method == 'POST':
        form = StudentForm(request.POST,instance=data)
        if form.is_valid():
            form.save()
            return redirect('student_view')
    else:
        form = StudentForm(instance=data)
    return render(request,'student_update.html',{'form':form})
def student_delete(request, id):
    student = Student.objects.get(id=id)
    if request.method == 'POST':
        student.delete()
        return redirect('student_view')

    return render(request, 'student_delete.html', {'student': student})
def student_page(request, id):
    student = Student.objects.get(id=id)
    return render(request,'student_page.html',{'student':student})