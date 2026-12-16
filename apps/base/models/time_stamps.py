from django.utils import timezone
from django.db import models
from .soft_deletes import SoftDeleteManager, SoftDeleteQuerySet


class CreatedTimeStampModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Created at")

    class Meta:
        abstract = True


class UpdatedTimeStampModel(models.Model):
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Updated at')

    class Meta:
        abstract = True


class DeletedTimeStampModel(models.Model):
    deleted_at = models.DateTimeField(null=True, blank=True, verbose_name='Deleted at')

    objects = SoftDeleteManager()
    # Создает менеджер со всеми методами SoftDeleteQuerySet, но без фильтрации alive() по умолчанию
    all_objects = SoftDeleteQuerySet.as_manager()

    @property
    def is_deleted(self):
        return self.deleted_at is not None

    def delete(self, using=None, keep_parents=False):
        """ Мягкое удаление одного объекта """
        self.deleted_at = timezone.now()
        self.save(update_fields=['deleted_at'])

    def hard_delete(self, using=None, keep_parents=False):
        """ Физическое удаление одного объекта из БД """
        super().delete(using=using, keep_parents=keep_parents)

    def restore(self):
        """ Восстановление одного объекта """
        self.deleted_at = None
        self.save(update_fields=['deleted_at'])

    class Meta:
        abstract = True
