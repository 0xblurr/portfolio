from .models import BlogPage
from .serializers import BlogPageSerializer
from rest_framework import viewsets
from django.shortcuts import render 

# Create your views here.
def index(request):
    return render(request, 'index.html')

class BlogPageViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = BlogPage.objects.order_by("-created_at")
    serializer_class = BlogPageSerializer

def error_404_view(request, exception):
    return render(request, 'index.html', status=404)