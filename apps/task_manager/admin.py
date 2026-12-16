from django.contrib import admin
from django.template.defaultfilters import truncatechars
from apps.task_manager.models import TaskModel, SubTaskModel, CategoryModel


class SubTaskInline(admin.TabularInline):
    model = SubTaskModel
    extra = 1  # Количество пустых форм для подзадач, отображаемых по умолчанию
    # fk_name = 'task'


@admin.action(description="Set status to 'Done'")
def make_status_done(modeladmin, request, queryset):
    for obj in queryset:
        obj.status = 'done'
        obj.save()


@admin.register(TaskModel)
class TaskAdmin(admin.ModelAdmin):
    list_display = ('short_title', 'description', 'status', 'deadline', 'created_at')
    # Подключаем инлайн-форму подзадач к основной форме задачи
    inlines = [SubTaskInline]
    actions = [make_status_done]

    @admin.display(description='Title')
    def short_title(self, obj):
        # truncatechars добавляет троеточие в конец, итоговая длина будет ровно 10 символов
        return truncatechars(obj.title, 10)


@admin.register(SubTaskModel)
class SubTaskAdmin(admin.ModelAdmin):
    list_display = ('title', 'description', 'task', 'status', 'deadline', 'created_at')
    actions = [make_status_done]


@admin.register(CategoryModel)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'is_deleted_status', 'deleted_at')
    list_filter = ('deleted_at',)
    search_fields = ('name',)
    readonly_fields = ('deleted_at',)
    actions = ['restore_selected', 'soft_delete_selected', 'hard_delete_selected']

    def get_queryset(self, request):
        """ Показываем в админке все записи, включая мягко удаленные """
        return CategoryModel.all_objects.all()

    @admin.display(boolean=True, description='Удалена')
    def is_deleted_status(self, obj):
        return obj.is_deleted

    @admin.action(description='Восстановить выбранные категории')
    def restore_selected(self, request, queryset):
        updated = queryset.restore()
        self.message_user(request, f'Восстановлено категорий: {updated}.')

    @admin.action(description='Мягко удалить выбранные категории')
    def soft_delete_selected(self, request, queryset):
        updated = queryset.delete()
        self.message_user(request, f'Перемещено в корзину: {updated}.')

    @admin.action(description='Удалить навсегда из БД')
    def hard_delete_selected(self, request, queryset):
        deleted_count, _ = queryset.hard_delete()
        self.message_user(request, f'Безвозвратно удалено из базы: {deleted_count}.')

    def delete_model(self, request, obj):
        """ Перехватываем одиночное удаление через кнопку на странице редактирования """
        obj.delete()

    def delete_queryset(self, request, queryset):
        """ Перехватываем стандартное действие Django «Удалить выбранные» """
        queryset.delete()
