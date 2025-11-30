from django.db import models

# Create your models here.
class Course(models.Model):

    title = models.CharField(max_length=200)
    description = models.TextField(max_length=100)
    duration = models.CharField(max_length=100)


    def __str__(self):
        return self.title


class Trainer(models.Model):

    name=models.CharField(max_length=100)
    experience=models.CharField(max_length=50)
    biography=models.TextField(max_length=200)


    def __str__(self):
        return self.name



