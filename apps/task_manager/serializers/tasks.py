from django.utils import timezone
from rest_framework.exceptions import ValidationError
from rest_framework.serializers import ModelSerializer, DateTimeField, StringRelatedField

from apps.task_manager.models import TaskModel


class TaskCreateSerializer(ModelSerializer):
    deadline = DateTimeField(default=timezone.now(),
                             input_formats=['%Y-%m-%d %H:%M:%S', 'ISO-8601'],
                             allow_null=True)

    class Meta:
        model = TaskModel
        fields = ['id','title','description','status','deadline','created_at']
        read_only_fields = ['id','created_at']

    def validate_deadline(self, value):
        if value < timezone.now():
            raise ValidationError('The deadline date must be in the future')
        return value


class TaskSerializer(ModelSerializer):
    categories = StringRelatedField(many=True, read_only=True)

    class Meta:
        model = TaskModel
        fields = ['id','title','description','categories', 'status','deadline','created_at']


class TaskDetailSerializer(ModelSerializer):
    categories = StringRelatedField(many=True, read_only=True)

    class Meta:
        model = TaskModel
        fields = '__all__'