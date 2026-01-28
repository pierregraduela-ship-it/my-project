from django.shortcuts import render,redirect,get_object_or_404
from .models import Student
from .forms import StudentForm
from django.contrib import messages
from django.contrib.auth.models import User

from django.contrib.auth import authenticate,login,logout
import re
from django.core.validators import validate_email
from django.core.exceptions import ValidationError




# Create your views here.


def home(request):
     return render(request, 'home.html')

def student_signup(request):
    if request.method == "POST":
        
        full_name = request.POST.get('full_name')
        username= request.POST.get('username')
        email= request.POST.get('email')
        password= request.POST.get('password')
        password2= request.POST.get('password2')

        if password != password2:
            messages.error(request,"Password don't match")
            return redirect('signup')
        if len(password) < 8:
            messages.error(request, "Password must contain at least 8 characters")
            return redirect('signup')

        # 3️⃣ Email valide (contient @ et format correct)
        try:
            validate_email(email)
        except ValidationError:
            messages.error(request, "Invalid email address")
            return redirect('signup')

        # 4️⃣ Username sans caractères spéciaux
        if not re.match(r'^[a-zA-Z0-9_]+$', username):
            messages.error(
                request,
                "Username must contain only letters, numbers, and underscores"
            )
            return redirect('signup')
        
        

        if User.objects.filter(username=username).exists():
                messages.error(request,'Username is already used!')
                return redirect('signup')
        if User.objects.filter(email=email).exists():
                messages.error(request,'Email is already used!')
                return redirect('signup')
        #verify
        user = User.objects.create_user(username=username,email=email,password=password2)
        user.save()
        messages.success(request,'account successfully created!')
        return redirect('student_list')
    return render(request,'signup.html')


def student_login(request):
     if request.method=="POST":
          username=request.POST.get("username")
          password=request.POST.get("password")

          user = authenticate(request,username=username,password=password)
          if user is not None:
               login(request,user)
               messages.success(request,'login success')
               return redirect('student_list')
          else:
               messages.error(request,"identifiant incorrect")
               return redirect('login')

     
     return render(request,'student_login.html')

def student_logout(request):
     logout(request)
     return redirect('home')
        

           
    



def student_list(request):
    students=Student.objects.all()
    return render(request,'student_list.html',{'students':students})
def student_create(request):
    if request.method == "POST":
        form=StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('student_list')
    else:
         
         form=StudentForm()
    return render(request,'student_form.html',{'form':form})
# def student_update(request,id):
#     student = get_object_or_404(Student, id=id)
#     if request.method == "POST":
#         form = StudentForm(request.POST, instance=student)
#         if form.is_valid():
#             form.save()
#             return redirect('student_list')
#     else:
#         form=StudentForm(instance=student)
#     return render(request,'student_form.html',{'form':form,'student':student})
def student_update(request, id):
    student = get_object_or_404(Student, id=id)
    if request.method == "POST":
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            messages.success(request, 'Student has been updated successfully !')
            return redirect('student_list')
    else:
        form = StudentForm(instance=student)
    return render(request, 'student_update.html', {'student': student})


def student_delete(request,id):
    student = get_object_or_404(Student, id=id)
    if request.method =='POST':
        student.delete()
        return redirect('student_list')
    return render(request, 'student_confirm_delete.html',{'student':student})

            

    




         
   
            
            
           
