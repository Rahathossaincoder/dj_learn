from rest_framework import serializers
from .models import tasks
class tasksSerializers(serializers.ModelSerializer):
    class Meta:
        model = tasks
        fields = ["id","title","description","completed","created_at","created_by"]