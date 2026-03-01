from django.db import models
from django.template.context_processors import request


class Category(models.Model):
    name=models.CharField("Category Name",max_length=100)

    def __str__(self):
        return self.name


class Post(models.Model):
    title = models.CharField("Post Title",max_length=255)
    category=models.ForeignKey(Category,on_delete=models.CASCADE,verbose_name="Category")
    description = models.TextField("Description",)
    image_url=models.CharField("Image Url",max_length=500)
    created_at = models.DateTimeField("Publish Date",auto_now_add=True)

    def __str__(self):
        return self.title

class Adv(models.Model):
    name=models.CharField("Adv Name",max_length=255,default="Adv Name")
    image_url = models.CharField("URL ссылка",max_length=255)

    def __str__(self):
        return self.name
