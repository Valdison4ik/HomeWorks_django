from rest_framework import filters, generics
# from django.shortcuts import get_object_or_404
# from rest_framework import status
# from rest_framework.response import Response
# from rest_framework.views import APIView
from rest_framework.pagination import PageNumberPagination

from apps.task_manager.models import SubTaskModel
from apps.task_manager.serializers import SubTaskCreateSerializer


class SubTaskPagination(PageNumberPagination):
    page_size = 3


class SubTaskListCreateView(generics.ListCreateAPIView):
    """
    Получение списка подзадач (с фильтрацией, поиском, сортировкой и пагинацией)
    и создание новой подзадачи.
    """
    queryset = SubTaskModel.objects.all()
    serializer_class = SubTaskCreateSerializer
    pagination_class = SubTaskPagination

    filterset_fields = ['status', 'deadline']
    search_fields = ['title', 'description']
    ordering_fields = ['created_at']
    ordering = ['-created_at']

    def get_queryset(self):
        queryset = super().get_queryset()
        task_title = self.request.query_params.get('task') or self.request.query_params.get('task_title')
        if task_title:
            queryset = queryset.filter(task__title__icontains=task_title)
        return queryset


class SubTaskDetailUpdateDeleteView(generics.RetrieveUpdateDestroyAPIView):
    """
    Получение, обновление (PUT/PATCH) и удаление конкретной подзадачи.
    """
    queryset = SubTaskModel.objects.all()
    serializer_class = SubTaskCreateSerializer


"""
class SubTaskListCreateView(APIView):
    def get(self, request):
        subtasks = SubTaskModel.objects.all().order_by('-created_at')

        task_title = request.query_params.get('task') or request.query_params.get('task_title')
        subtask_status = request.query_params.get('status')

        if task_title:
            subtasks = subtasks.filter(task__title__icontains=task_title)

        if subtask_status:
            subtasks = subtasks.filter(status__iexact=subtask_status)

        paginator = SubTaskPagination()
        paginated_subtasks = paginator.paginate_queryset(subtasks, request, view=self)

        serializer = SubTaskCreateSerializer(paginated_subtasks, many=True)
        # return Response(serializer.data, status=status.HTTP_200_OK)
        return paginator.get_paginated_response(serializer.data)

    def post(self, request):
        serializer = SubTaskCreateSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class SubTaskDetailUpdateDeleteView(APIView):
    def get_object(self, pk):
        return get_object_or_404(SubTaskModel, pk=pk)

    def get(self, request, pk):
        subtask = self.get_object(pk)
        serializer = SubTaskCreateSerializer(subtask)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, pk):
        subtask = self.get_object(pk)
        serializer = SubTaskCreateSerializer(subtask, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def patch(self, request, pk):
        subtask = self.get_object(pk)
        serializer = SubTaskCreateSerializer(subtask, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        subtask = self.get_object(pk)
        subtask.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
"""
