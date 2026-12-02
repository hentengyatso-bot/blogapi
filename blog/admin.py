from django.contrib import admin
from .models import BlogPost
from .models import Category

admin.site.register(BlogPost)
admin.site.register(Category)
