from django.db import models

# Create your models here.

class Book(models.Model):
    title = models.CharField(max_length=200)
    image = models.ImageField(upload_to='books/')
    available = models.BooleanField(default=True)

    def __str__(self):
        return self.title