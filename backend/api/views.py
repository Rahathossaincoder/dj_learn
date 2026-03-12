from django.db.models import QuerySet
from django.shortcuts import render

# Create your views here.

from rest_framework import generics
#generics contains update or delete things

from .models import BlogPost
from .serializers import BlogPostSerializers

class BlogPostListCreate(generics.ListCreateAPIView):
    queryset = BlogPost.objects.all()
    serializer_class = BlogPostSerializers

class BlogPostRetrieveUpdateDestroy(generics.RetrieveUpdateDestroyAPIView):
    queryset = BlogPost.objects.all()
    serializer_class = BlogPostSerializers
    lookup_field = 'pk'