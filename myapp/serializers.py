from rest_framework import serializers
from .models import BlogPage, Memories

class BlogPageSerializer(serializers.ModelSerializer):
    class Meta:
        model = BlogPage
        fields = ['uuid', 'title', 'content', 'created_at', 'updated_at']
        
class MemoriesSerializer(serializers.ModelSerializer):
    class Meta:
        model = Memories
        fields = ['uuid', 'title', 'content', 'created_at', 'updated_at']


