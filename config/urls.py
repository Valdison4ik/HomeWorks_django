"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter

from apps.task_manager.views import (TaskListCreateView, TaskDetailUpdateDeleteView,
                                     # create_task, list_task, task_detail,
                                     statistic_task,
                                     SubTaskListCreateView, SubTaskDetailUpdateDeleteView,
                                     CategoryViewSet)

router = DefaultRouter()
router.register('categories', CategoryViewSet, basename='category')


urlpatterns = [
    path('admin/', admin.site.urls),
    # path('api/v1/task/', list_task, name='list_task'),
    # path('api/v1/task/', create_task, name='create_task'),
    path('api/v1/task/', TaskListCreateView.as_view(), name='tasks'),
    path('api/v1/task/<int:pk>/', TaskDetailUpdateDeleteView.as_view(), name='task_by_id'),
    path('api/v1/task/statistic/', statistic_task, name='statistic_task'),
    path('api/v1/subtasks/', SubTaskListCreateView.as_view(), name='subtasks'),
    path('api/v1/subtasks/<int:pk>/', SubTaskDetailUpdateDeleteView.as_view(), name='subtask_by_id'),
    path('api/v1/', include(router.urls)),
]
