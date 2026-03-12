from django.urls import path
from .import views
from rest_framework_simplejwt.views import TokenObtainPairView

urlpatterns = [
    path("", views.tasksListCreate.as_view(), name = "home-task"),
    path("<int:pk>/", views.tasksRetrieveUpdateDestroy.as_view(), name = "task-update")
]
