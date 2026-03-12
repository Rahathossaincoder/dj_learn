from django.db.models import QuerySet
from django.shortcuts import render
from rest_framework.permissions import IsAuthenticated

# Create your views here.

from rest_framework import generics
#generics contains update or delete things

from .models import tasks
from .serializers import tasksSerializers

class tasksListCreate(generics.ListCreateAPIView):
    queryset = tasks.objects.all()
    serializer_class = tasksSerializers
    permission_classes = [IsAuthenticated]

class tasksRetrieveUpdateDestroy(generics.RetrieveUpdateDestroyAPIView):
    queryset = tasks.objects.all()
    serializer_class = tasksSerializers
    lookup_field = 'pk'
    permission_classes = [IsAuthenticated]