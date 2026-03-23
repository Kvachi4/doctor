from django.db import models

class Service(models.Model):
    title = models.CharField(max_length=200, verbose_name="დასახელება")
    description = models.TextField(verbose_name="აღწერა", blank=True)

    def __str__(self):
        return self.title

class Doctor(models.Model):
    name = models.CharField(max_length=100, verbose_name="სახელი და გვარი")
    specialty = models.CharField(max_length=100, verbose_name="სპეციალობა")
    photo = models.ImageField(upload_to='doctors/', blank=True, verbose_name="ფოტო")
    bio = models.TextField(blank=True, verbose_name="ბიოგრაფია")

    def __str__(self):
        return self.name

class Advice(models.Model):
    title = models.CharField(max_length=200, verbose_name="სათაური")
    content = models.TextField(verbose_name="შინაარსი")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
