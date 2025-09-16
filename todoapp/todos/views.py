from django.template import loader
from django.shortcuts import render,get_object_or_404,redirect
from django.contrib.auth import login, authenticate ,logout
from django.contrib.auth.decorators import login_required
from .models import todos
from .forms import AddTodoForm,UserRegistrationForms, UserLoginForm
from django.contrib.auth.models import User


@login_required
def home(request):
    todos_list = todos.objects.filter(user=request.user)
    context = {"todos_list": todos_list}
    return render(request, "todos/home.html", context)

@login_required
def todo_list(request):
    todos_list = todos.objects.filter(user=request.user)
    context = {"todos_list": todos_list}
    return render(request,'todos/todo.html',context)

@login_required
def todos_details(request,todos_id):
    todos_details = todos.objects.get(pk=todos_id)
    if todos_details.user==request.user:
        template=loader.get_template("todos/todo_detail.html")
        return render(request,"todos/todo_detail.html",{'error':'task does not exist.'})
    return render(request,"404.html",{'error':'task does not exist.'})

@login_required
def add_todo(request):
    if request.method == "POST":
        form = AddTodoForm(request.POST)
        if form.is_valid():
            todo=form.save(commit=False)
            todo.user=request.user
            todo.save()
            return redirect('home')
    else:
        form = AddTodoForm()
    return render(request, "todos/add_todo.html", {'form': form})

@login_required
def edit_todo(request,todos_id):
    todo = get_object_or_404(todos, pk=todos_id)
    if todo.user==request.user:
        if request.method == "POST":
            form = AddTodoForm(request.POST, instance=todo)
            if form.is_valid():
                form.save()
                return redirect('home',)
        else:
            form = AddTodoForm(instance=todo)
        return render(request, "todos/add_todo.html", {'form': form})
    return render(request, "todos/404.html", {'error': 'task does not exist'})

@login_required
def delete_todo(request,todos_id):
    todo = get_object_or_404(todos, pk=todos_id)
    if todo.user==request.user:
        if request.method == "POST":
            todo.delete()
            return redirect('home')
        return render(request, "todos/delete.html",{"todo":todo} )
    return render(request, "todos/404.html", {'error': 'task does not exist'})

def createuser(request):
    if request.method == "POST":
        form=UserRegistrationForms(request.POST)
        if form.is_valid():
            user=form.save(commit=False)
            user.set_password(form.cleaned_data['password1'])
            form.save()
            login(request,user)
            return redirect("home")
    else:
        form=UserRegistrationForms()
    return render(request, "registration/register.html", {'form': form})

def loginuser(request):
    if request.method == "POST":
        form=UserLoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']
            try:
                user=User.objects.get(email=email)
                if user.check_password(password):
                    login(request,user)
                    return redirect("home")
                else:
                    error='Incorrect password'
                    return render(request, "registration/login.html",{'error':error,'form':form})
            except User.DoesNotExist:
                error="user not found"
                return render(request, "registration/login.html",{'error':error,'form':form})
    else:
        form=UserLoginForm()
    return render(request, "registration/login.html",{'form':form})

@login_required
def logout(request):
    if request.method=='POST':
        logout(request,request.user)
        return redirect('login')
    return render(request, "registration/log_out.html")    



