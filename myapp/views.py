from .models import BlogPage
from .serializers import BlogPageSerializer
from rest_framework import viewsets
from django.shortcuts import render 

# Create your views here.
def index(request):
    return render(request, 'index.html')

class BlogPageViewSet(viewsets.ReadOnlyModelViewSet):
    
    def get_queryset(self):
        queryset = self.queryset
        params = self.request.query_params
        if "type" in params:
            queryset = queryset.filter(type__isnull=False)
            if params["type"]:
                queryset = queryset.filter(type=params["type"])
        if "project" in params:
            queryset = queryset.filter(project__isnull=False)
            if params["project"]:
                queryset = queryset.filter(project=params["project"])
        return queryset.order_by("-created_at")

    queryset = BlogPage.objects.all()
    serializer_class = BlogPageSerializer

def error_404_view(request, exception):
    return render(request, 'index.html', status=404)