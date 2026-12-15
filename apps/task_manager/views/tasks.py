from django.utils import timezone
from django.db.models import Count, Q
# from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status
from rest_framework import filters, generics
from rest_framework.exceptions import ValidationError


from apps.task_manager.serializers import TaskCreateSerializer, TaskSerializer, TaskDetailSerializer
from apps.task_manager.models import TaskModel
from apps.base.models import Statuses
from apps.base.constants import DAYS_OF_WEEK


class TaskListCreateView(generics.ListCreateAPIView):
    """
    Получение списка задач (с фильтрацией, поиском и сортировкой)
    и создание новой задачи.
    """
    queryset = TaskModel.objects.all()

    filterset_fields = ['status', 'deadline']
    search_fields = ['title', 'description']
    ordering_fields = ['created_at']
    ordering = ['-created_at']

    def get_serializer_class(self):
        if self.request.method == 'POST':
            return TaskCreateSerializer
        return TaskSerializer

    def get_queryset(self):
        queryset = super().get_queryset()

        day_param = self.request.query_params.get('day')
        if day_param:
            week_day_num = DAYS_OF_WEEK.get(day_param.strip().lower())
            if week_day_num is None:
                raise ValidationError({'error': f'Некорректный день недели: "{day_param}".'})
            queryset = queryset.filter(deadline__week_day=week_day_num)

        return queryset


class TaskDetailUpdateDeleteView(generics.RetrieveUpdateDestroyAPIView):
    """
    Получение детальной информации, обновление и удаление конкретной задачи.
    """
    queryset = TaskModel.objects.all()

    def get_serializer_class(self):
        if self.request.method == 'GET':
            return TaskDetailSerializer
        return TaskCreateSerializer


@api_view(['GET'])
def statistic_task(request):
    """  Статистика задач:
    общее количество задач,
    количество задач по каждому статусу и
    количество просроченных задач.
    """
    now = timezone.now()

    # Выполняем агрегацию одним запросом к БД
    statistic = TaskModel.objects.aggregate(
        total=Count('id'),
        new=Count('id', filter=Q(status=Statuses.NEW)),
        in_progress=Count('id', filter=Q(status=Statuses.IN_PROGRESS)),
        pending=Count('id', filter=Q(status=Statuses.PENDING)),
        blocked=Count('id', filter=Q(status=Statuses.BLOCKED)),
        done=Count('id', filter=Q(status=Statuses.DONE)),
        overdue=Count('id', filter=Q(deadline__lt=now) & ~Q(status=Statuses.DONE)
                      ),
    )

    data = {
        'total': statistic['total'],
        'by_status': {
            Statuses.NEW: statistic['new'],
            Statuses.IN_PROGRESS: statistic['in_progress'],
            Statuses.PENDING: statistic['pending'],
            Statuses.BLOCKED: statistic['blocked'],
            Statuses.DONE: statistic['done'],
        },
        'overdue': statistic['overdue'],
    }

    return Response(data,
                    status=status.HTTP_200_OK)

"""
@api_view(['GET'])
def list_task(request):
    tasks = TaskModel.objects.all()

    day_param = request.query_params.get('day')

    if day_param:
        week_day_num = DAYS_OF_WEEK.get(day_param.strip().lower())

        if week_day_num is None:
            return Response(
                {'error': f'Некорректный день недели: "{day_param}".'},
                status=status.HTTP_400_BAD_REQUEST
            )

        # Фильтруем по дню недели поля deadline
        tasks = tasks.filter(deadline__week_day=week_day_num)

    serializer = TaskSerializer(tasks, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(['POST'])
def create_task(request: Request) -> Response:
    new_task = TaskCreateSerializer(data=request.data)

    if new_task.is_valid(raise_exception=True):
        new_task.save()
        return Response(new_task.data,
                        status=status.HTTP_201_CREATED)

    return Response(new_task.errors,
                    status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
def task_detail(request, pk):
    try:
        task = TaskModel.objects.get(pk=pk)
    except TaskModel.DoesNotExist:
        return Response({'error': 'Task not found'}, status=status.HTTP_404_NOT_FOUND)
    serializer = TaskDetailSerializer(task)
    return Response(serializer.data, status=status.HTTP_200_OK)
"""

