from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.http import HttpResponse
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .models import todo
from django.contrib.auth.decorators import login_required

@login_required
def home(request):
    if request.method == 'POST':
        task = request.POST.get('task')
        new_todo = todo(user=request.user, todo_name=task)
        new_todo.save()

    all_todos = todo.objects.filter(user=request.user)
    context = {
        'todos': all_todos
    }
    return render(request,'todo.html',context)

def SignupPage(request):
    if request.user.is_authenticated:
        return redirect('home-page')
    if request.method=='POST':
        uname=request.POST.get('username')
        email=request.POST.get('email')
        pass1=request.POST.get('password1')
        pass2=request.POST.get('password2')
        get_all_users_by_username= User.objects.filter(username=uname)
        if get_all_users_by_username:
            messages.error(request,'User already exist')
            return redirect('register-page')
        elif pass1!=pass2:
            messages.error(request, 'password and confirm password not matched!!!')
            return redirect('register-page')
        elif len(pass1) < 3:
            messages.error(request, 'Password must be at least 3 characters')
            return redirect('register-page')
        # print(uname,email,pass1,pass2)
        # return HttpResponse("user has been created successfully")
        # if pass1!=pass2:
        #     # return HttpResponse("password and incorrect password not matched!!!")
        #     return render(request, 'alert.html', {'error': 'Passwords do not match!'})
        else:
            my_user=User.objects.create_user(uname,email,pass1)
            my_user.save()
            print(my_user)
            return redirect('login-page')
    return render(request,'register.html',{})

def LoginPage(request):
    if request.user.is_authenticated:
        return redirect('home-page')
    if request.method=='POST':
        uname=request.POST.get('uname')
        pass1=request.POST.get('pass')
        print("username:", uname, "password:", pass1)

        user = authenticate(request, username=uname, password=pass1)
        if user is not None:
            login(request,user)
            login(request, user)
            messages.success(request, f"Welcome {uname}!")
            return redirect('home-page')
        else:
            messages.error(request, "Username or password is incorrect")
            return redirect('login-page')
    return render(request,'login.html',{})


def LogoutPage(request):
    logout(request)
    return redirect('login-page')

@login_required
def DeleteTask(request,name):
    get_todo = todo.objects.get(user=request.user, todo_name=name)
    get_todo.delete()
    return redirect('home-page')

@login_required                                
def Update(request,name):
    get_todo = todo.objects.get(user=request.user, todo_name=name)
    get_todo.status=True
    get_todo.save()
    return redirect('home-page')