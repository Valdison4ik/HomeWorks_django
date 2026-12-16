from rest_framework.serializers import ModelSerializer
from rest_framework.exceptions import ValidationError

from apps.task_manager.models import CategoryModel


class CategoryCreateSerializer(ModelSerializer):
    class Meta:
        model = CategoryModel
        fields = ['pk', 'name', 'is_deleted']
        read_only_fields = ['is_deleted']

    def create(self, validated_data):
        name = validated_data.get('name')

        if CategoryModel.objects.filter(name__iexact=name).exists():
            raise ValidationError({
                'name': 'Категория с таким названием уже существует.'
            })

        return super().create(validated_data)

    def update(self, instance, validated_data):
        name = validated_data.get('name', instance.name)

        if CategoryModel.objects.filter(name__iexact=name).exclude(pk=instance.pk).exists():
            raise ValidationError({
                'name': 'Категория с таким названием уже существует.'
            })

        return super().update(instance, validated_data)
