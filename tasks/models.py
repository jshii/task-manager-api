from django.db import models

# Create your models here.

class Task(models.Model):
    title = models.CharField(max_length=100)
    des = models.TextField()
    completed =models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def mark_as_completed(self):
        self.completed=True
        self.save()
    def mark_as_pending(self):
        self.completed=False
        self.save()