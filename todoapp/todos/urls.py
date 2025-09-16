from django.urls import path

from . import views

urlpatterns =[
    path("",views.home,name="home"),
    path("task",views.todo_list,name="task"),
    path("todo/<int:todos_id>/", views.todos_details, name="todo_list"),
    path("addtodo/", views.add_todo, name="addtodo"),
    path("edittodo/<int:todos_id>/", views.edit_todo, name="edittodo"),
    path("deletetodo/<int:todos_id>/", views.delete_todo, name="deletetodo"),
    path("register", views.createuser, name='register'),
    path("login", views.loginuser, name='login'),
    path("logout", views.logout, name='logout') 
]