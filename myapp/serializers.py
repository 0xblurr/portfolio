from rest_framework import serializers
from .models import BlogPage

class BlogPageSerializer(serializers.ModelSerializer):
    class Meta:
        model = BlogPage
        fields = ['uuid', 'title', 'content', 'created_at', 'updated_at', 'type', 'project', 'excerpt']


