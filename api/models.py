from django.db import models

# Create your models here.
class User(models.Model):
    name = models.CharField(max_length=100, default="John Doe")
    age = models.IntegerField(default=18)  # Added default value

    def __str__(self):
        return self.name