from django.db import models
from django_ckeditor_5.fields import CKEditor5Field

class Category(models.Model):
    name = models.CharField(max_length = 100)
    def __str__(self):
        return self.name
    
class BlogPost(models.Model):
    title = models.CharField(max_length=100)
    
    
    content = CKEditor5Field('Content', config_name='extends')
    
    author = models.CharField(max_length=100, default='Anonymous')
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='posts', null = True, blank = True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.title