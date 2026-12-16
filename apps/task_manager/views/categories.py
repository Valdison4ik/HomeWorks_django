from django.db.models import Count
from django.shortcuts import get_object_or_404
from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from apps.task_manager.models import CategoryModel
from apps.task_manager.serializers import CategoryCreateSerializer


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = CategoryModel.objects.all()
    serializer_class = CategoryCreateSerializer

    @action(detail=False, methods=['get'], url_path='count-tasks')
    def count_tasks(self, request):
        categories = self.get_queryset().annotate(tasks_count=Count('tasks'))
        data = [
            {
                'id': category.id,
                'name': category.name,
                'tasks_count': category.tasks_count,
            }
            for category in categories
        ]
        return Response(data, status=status.HTTP_200_OK)

    @action(detail=True, methods=['post'], url_path='restore')
    def restore(self, request, pk=None):
        """ Восстановление мягко удаленной категории по ID """
        category = get_object_or_404(CategoryModel.all_objects, pk=pk)

        if not category.is_deleted:
            return Response(
                {'detail': 'Категория не удалена и не требует восстановления.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        category.restore()
        serializer = self.get_serializer(category)
        return Response(serializer.data, status=status.HTTP_200_OK)

    @action(detail=False, methods=['get'], url_path='deleted')
    def deleted_list(self, request):
        """ Просмотр списка всех мягко удаленных категорий (корзина) """
        deleted_categories = CategoryModel.all_objects.dead()
        serializer = self.get_serializer(deleted_categories, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
