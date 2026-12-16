from django.db import models
from apps.base.models import DeletedTimeStampModel, SoftDeleteManager


class CategoryModel(DeletedTimeStampModel, models.Model):
    """ Категория выполнения """
    name = models.CharField(max_length=100,
                             unique=True,
                             verbose_name='Category'
                             )

    # Переопределяем менеджер по умолчанию
    objects = SoftDeleteManager()
    # Дополнительный менеджер для доступа ко всем записям (включая удаленные, например, для админки)
    all_objects = models.Manager()

    @property
    def is_deleted(self):
        return self.deleted_at is not None

    def __str__(self):
        return self.name

    class Meta:
        db_table = 'categories'
        verbose_name = 'Category'
        verbose_name_plural = 'Categories'
