from django.db import models
from django.contrib.auth.models import User


class todos(models.Model):
    todo_title=models.CharField(max_length=50)
    todo_discription=models.TextField(max_length=200)
    creation_date=models.DateField(auto_now_add=True)
    due_date=models.DateField()
    completed=models.BooleanField(default=False)
    user=models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return self.todo_title
    
