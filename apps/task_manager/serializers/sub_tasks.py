from django.utils import timezone
from rest_framework.serializers import ModelSerializer, DateTimeField, SlugRelatedField

from apps.task_manager.models import SubTaskModel, TaskModel


class SubTaskCreateSerializer(ModelSerializer):
    task = SlugRelatedField(slug_field='title', queryset=TaskModel.objects.all())
    deadline = DateTimeField(default=timezone.now,
                             input_formats=['%Y-%m-%d %H:%M:%S', 'iso-8601'],
                             allow_null=True)

    class Meta:
        model = SubTaskModel
        fields = ['pk', 'title', 'description', 'task', 'status', 'deadline', 'created_at']
        read_only_fields = ['pk', 'created_at']


class SubTaskSerializer(ModelSerializer):
    class Meta:
        model = SubTaskModel
        fields = ['pk', 'title', 'description', 'task', 'status', 'deadline', 'created_at']
        read_only_fields = ['pk', 'created_at']
