from django.db import models

class Blog(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    author = models.CharField(max_length=100)
    id = models.IntegerField(primary_key=True)
    photo = models.ImageField(upload_to='uploads')


    def __str__(self):
        return self.title

class Students(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    author = models.CharField(max_length=100)