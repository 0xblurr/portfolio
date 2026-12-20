from .models import BlogPage, Memories
from .serializers import BlogPageSerializer, MemoriesSerializer
from rest_framework import viewsets
from django.shortcuts import render 

def index(request):
    return render(request, 'index.html')

class BlogPageViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = BlogPage.objects.order_by("-created_at")
    serializer_class = BlogPageSerializer
    
class MemoriesViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Memories.objects.order_by("-created_at")
    serializer_class = MemoriesSerializer

def error_404_view(request, exception):
    return render(request, 'index.html', status=404)