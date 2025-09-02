from django.shortcuts import render,redirect
from.models import Student
from.forms import StudentForm


def home(request):
     data=Student.objects.all()
     return render(request,"index.html",{"std_data":data})

def create_Student(request):
    if request.method == "POST":
        form=StudentForm(request.POST)
        
        if form.is_valid():
            form.save()
            return redirect("home")
    else:
            form=StudentForm()
    return render(request,"form.html",{"std_form":form})

