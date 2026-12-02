from rest_framework import serializers
from .models import BlogPost

class BlogPostSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source ='category.name', read_only=True)
    class Meta:
        model = BlogPost
        fields = '__all__'